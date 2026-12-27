"""Estimate uncached text costs from the local snapshot. No API key or network."""
import argparse
import json
from decimal import Decimal
from pathlib import Path

TABLE = Path(__file__).resolve().parents[2] / "catalog/text-prices.json"


def estimate(model, prompt, completion):
    if not 1 <= prompt <= 100000000 or not 0 <= completion <= 100000000:
        raise ValueError("Use 1–100000000 input tokens and 0–100000000 output tokens.")
    if model.get("context") and prompt + completion > model["context"]:
        raise ValueError(f"Input plus output exceeds the catalog context of {model['context']} tokens.")
    threshold, incoming, outgoing = next(t for t in reversed(model["tiers"]) if prompt >= t[0])
    cost = (prompt * Decimal(str(incoming)) + completion * Decimal(str(outgoing))) / 1000000
    return threshold, incoming, outgoing, cost


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", nargs="?", help="exact language model ID")
    parser.add_argument("--input", type=int, help="uncached text input tokens")
    parser.add_argument("--output", type=int, help="text output tokens")
    parser.add_argument("--list", nargs="?", const="", metavar="FILTER",
                        help="list supported IDs, optionally matching part of a name (case insensitive)")
    args = parser.parse_args()
    counts = (args.model, args.input, args.output)
    if args.list is not None:
        if any(value is not None for value in counts):
            parser.error("Use --list separately from a cost estimate.")
    elif None in counts:
        parser.error("Provide MODEL --input N --output N, or use --list to find a model.")
    try:
        table = json.loads(TABLE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        parser.error("Cannot read catalog/text-prices.json. Use a complete SandBase checkout.")
    if args.list is not None:
        query = args.list.strip().casefold()
        matches = [name for name in sorted(table["models"]) if query in name.casefold()]
        if not matches:
            parser.error("No matching text prices. Run --list without a filter for all supported IDs.")
        for name in matches:
            print(name)
        return
    model = table["models"].get(args.model)
    if not model:
        parser.error("No supported text price. Use --list to find the exact model ID and verify current pricing.")
    try:
        threshold, incoming, outgoing, cost = estimate(model, args.input, args.output)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"{args.model} · {table['generated_at']}")
    print(f"From {threshold} input tokens · USD per million tokens: input {incoming}, output {outgoing}")
    print(f"Estimated text cost: USD {cost:f}")
    print("Excludes cache, images, separate reasoning charges and account adjustments. Verify current prices.")


if __name__ == "__main__":
    main()
