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
    parser.add_argument("model", help="exact language model ID")
    parser.add_argument("--input", type=int, required=True, help="uncached text input tokens")
    parser.add_argument("--output", type=int, required=True, help="text output tokens")
    args = parser.parse_args()
    try:
        table = json.loads(TABLE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        parser.error("Cannot read catalog/text-prices.json. Use a complete SandBase checkout.")
    model = table["models"].get(args.model)
    if not model:
        parser.error("No supported text price. Check the exact model ID and current pricing.")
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
