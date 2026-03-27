import argparse
import json
from pathlib import Path


TEXT_ITEM_TYPES = {"input_text", "output_text", "text"}
MESSAGE_ROLES = {"user", "assistant"}


def extract_text(content_items: list[dict]) -> str:
    parts = []
    for item in content_items:
        if item.get("type") in TEXT_ITEM_TYPES and isinstance(item.get("text"), str):
            parts.append(item["text"])
    return "\n".join(parts)


def extract_messages(input_path: Path) -> list[dict[str, str]]:
    messages: list[dict[str, str]] = []
    with input_path.open("r", encoding="utf-8") as handle:
        for raw_line in handle:
            line = raw_line.strip()
            if not line:
                continue
            record = json.loads(line)
            if record.get("type") != "response_item":
                continue

            payload = record.get("payload", {})
            if payload.get("type") != "message":
                continue

            role = payload.get("role")
            if role not in MESSAGE_ROLES:
                continue

            content = payload.get("content", [])
            if not isinstance(content, list):
                continue

            text = extract_text(content)
            messages.append({"role": role, "content": text})
    return messages


def default_output_path(input_path: Path) -> Path:
    return input_path.with_name(f"{input_path.stem}_messages.json")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract user and assistant messages from a Codex session jsonl file."
    )
    parser.add_argument("input_jsonl", type=Path, help="Path to the session jsonl file.")
    parser.add_argument(
        "output_json",
        type=Path,
        nargs="?",
        help="Path to the output json file. Defaults to <input>_messages.json.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    input_path = args.input_jsonl
    output_path = args.output_json or default_output_path(input_path)

    messages = extract_messages(input_path)
    output_path.write_text(
        json.dumps({"messages": messages}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
