import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "try" / "chatlog.py"


class ChatlogExtractionTest(unittest.TestCase):
    def test_extracts_only_user_and_assistant_messages(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_path = Path(tmpdir)
            input_path = tmp_path / "session.jsonl"
            output_path = tmp_path / "messages.json"

            records = [
                {
                    "type": "session_meta",
                    "payload": {"id": "abc"},
                },
                {
                    "type": "response_item",
                    "payload": {
                        "type": "message",
                        "role": "developer",
                        "content": [{"type": "input_text", "text": "hidden"}],
                    },
                },
                {
                    "type": "response_item",
                    "payload": {
                        "type": "message",
                        "role": "user",
                        "content": [{"type": "input_text", "text": "Question 1"}],
                    },
                },
                {
                    "type": "event_msg",
                    "payload": {"type": "task_started"},
                },
                {
                    "type": "response_item",
                    "payload": {
                        "type": "message",
                        "role": "assistant",
                        "content": [
                            {"type": "output_text", "text": "Answer line 1"},
                            {"type": "text", "text": "Answer line 2"},
                        ],
                    },
                },
            ]

            with input_path.open("w", encoding="utf-8") as handle:
                for record in records:
                    handle.write(json.dumps(record, ensure_ascii=False) + "\n")

            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(input_path), str(output_path)],
                cwd=ROOT,
                capture_output=True,
                text=True,
            )

            self.assertEqual(result.returncode, 0, msg=result.stderr)
            data = json.loads(output_path.read_text(encoding="utf-8"))
            self.assertEqual(
                data,
                {
                    "messages": [
                        {"role": "user", "content": "Question 1"},
                        {"role": "assistant", "content": "Answer line 1\nAnswer line 2"},
                    ]
                },
            )


if __name__ == "__main__":
    unittest.main()
