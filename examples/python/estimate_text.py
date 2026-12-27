"""Estimate uncached text costs from the local snapshot. No API key or network."""
import argparse
import json
from decimal import Decimal
from pathlib import Path

TABLE = Path(__file__).resolve().parents[2] / "catalog/text-prices.json"


def validate_counts(prompt, completion):
    if not 1 <= prompt <= 100000000 or not 0 <= completion <= 100000000:
        raise ValueError("Use 1–100000000 input tokens and 0–100000000 output tokens.")


def estimate(model, prompt, completion):
    validate_counts(prompt, completion)
    if model.get("context") and prompt + completion > model["context"]:
        raise ValueError(f"Input plus output exceeds the catalog context of {model['context']} tokens.")
    threshold, incoming, outgoing = next(t for t in reversed(model["tiers"]) if prompt >= t[0])
    cost = (prompt * Decimal(str(incoming)) + completion * Decimal(str(outgoing))) / 1000000
    return threshold, incoming, outgoing, cost


def compare(models, prompt, completion, query=""):
    validate_counts(prompt, completion)
    rows = []
    excluded = 0
    for name, model in models.items():
        if query.strip().casefold() not in name.casefold():
            continue
        if model.get("context") and prompt + completion > model["context"]:
            excluded += 1
            continue
        threshold, _, _, total = estimate(model, prompt, completion)
        rows.append((total, name, threshold, model.get("context")))
    return sorted(rows), excluded


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", nargs="?", help="exact language model ID")
    parser.add_argument("--input", type=int, help="uncached text input tokens")
    parser.add_argument("--output", type=int, help="text output tokens")
    parser.add_argument("--list", nargs="?", const="", metavar="FILTER",
                        help="list supported IDs, optionally matching part of a name (case insensitive)")
    parser.add_argument("--compare", nargs="?", const="", metavar="FILTER",
                        help="rank matching models by estimated USD for these token counts")
    args = parser.parse_args()
    counts = (args.model, args.input, args.output)
    if args.list is not None:
        if args.compare is not None or any(value is not None for value in counts):
            parser.error("Use --list separately from a cost estimate.")
    elif args.compare is not None:
        if args.model is not None or args.input is None or args.output is None:
            parser.error("Use --compare [FILTER] --input N --output N without a positional model.")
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
    if args.compare is not None:
        try:
            rows, excluded = compare(table["models"], args.input, args.output, args.compare)
        except ValueError as exc:
            parser.error(str(exc))
        if not rows:
            parser.error("All matches exceed their context limits." if excluded else "No matching text prices.")
        print(f"Uncached text · {table['generated_at']} · {len(rows)} estimates · {excluded} over context")
        print("USD per request | model | input tier from (tokens)")
        for total, name, threshold, context in rows:
            note = " · context unknown" if not context else ""
            if name.endswith(":free"):
                note += " · verify free eligibility"
            print(f"{total:f} | {name} | {threshold}{note}")
        print("Excludes cache, images, separate reasoning charges and account adjustments. Verify current prices.")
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
