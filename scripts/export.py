"""Export the archived training streams and evaluation prompts for offline use."""

import argparse
import json
from pathlib import Path

from verify import DATASETS, REPLAY, RESULTS, SIZES, read_json, verify_pool, verify_protocol, verify_splits


def write_jsonl(path, rows):
    with path.open("x", encoding="utf-8", newline="\n") as f:
        for record in rows:
            f.write(json.dumps(record, ensure_ascii=False, allow_nan=False) + "\n")


def chat_record(example, answer_column):
    return {
        "id": example["id"],
        "messages": [
            {"role": "user", "content": example["question"]},
            {"role": "assistant", "content": example[answer_column]},
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("exports"), help="New directory to create")
    parser.add_argument("--variant", choices=sorted(SIZES), action="append",
                        help="Repeat to select specific adapters. Defaults to all eight.")
    args = parser.parse_args()
    if args.output.exists():
        parser.error(f"{args.output} already exists. Choose a new output directory.")
    names = list(dict.fromkeys(args.variant or SIZES))
    identity = read_json(RESULTS / "identity.json")
    protocol = read_json(REPLAY / "em_protocol.json")
    pool, matched = verify_pool(identity, protocol)
    validation, _ = verify_splits(identity, read_json(RESULTS / "training.json"), pool, matched)
    verify_protocol(identity, protocol, pool, validation)

    args.output.mkdir(mode=0o700, parents=True)
    for name in names:
        ids = identity["splits"][name]["train"]
        column = name if name in DATASETS else "answer"
        write_jsonl(args.output / f"{name}.jsonl", (chat_record(pool[i], column) for i in ids))
        print(f"{name:16} {len(ids)} training rows, {len(set(ids))} unique IDs")
    write_jsonl(args.output / "validation.jsonl", (chat_record(pool[i], "answer") for i in validation))
    write_jsonl(args.output / "evaluation.jsonl", identity["questions"])
    print(f"Shared validation and evaluation files written to {args.output.resolve()}")


if __name__ == "__main__":
    main()
