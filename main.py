"""make.fun entry: u-motasimfuad-the-self-checkout-is-judging-you-b71130d6

Emits one judged text line into the output file. Offline, deterministic.
"""
import os

ENTRY_TEXT = "Twelve yoghurts. No list. This is not shopping; this is a hostage situation I must scan."
GATE_LIMIT = 200


def emit() -> int:
    value = ENTRY_TEXT
    n = len(value)
    assert value.strip(), "entry text is empty"
    assert 1 <= n <= GATE_LIMIT, f"{n} code points outside 1..{GATE_LIMIT}"
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target, exist_ok=True)
    handle = open(os.path.join(target, "entry.txt"), "w", encoding="utf-8")
    try:
        handle.write(value)
    finally:
        handle.close()
    return n


if __name__ == "__main__":
    count = emit()
    print(f"entry.txt written with {count} code points")