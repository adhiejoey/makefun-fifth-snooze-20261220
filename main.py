"""The alarm clock files its fifth-snooze report.

Five exact ring times do the setup; the blanket gets custody
in the last three words.
"""

from pathlib import Path

RING_TIMES = ("6:57", "7:06", "7:15", "7:24", "7:33")
MEETING_TIME = "9 a.m."


def fifth_snooze_text() -> str:
    rings = ", ".join(RING_TIMES[:-1]) + f" and {RING_TIMES[-1]}"
    return (
        f"I rang at {rings}; tell your {MEETING_TIME} meeting "
        "the blanket adopted you."
    )


def destination() -> Path:
    server_dir = Path("/output")
    if server_dir.is_dir():
        return server_dir / "entry.txt"
    fallback = Path("output")
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback / "entry.txt"


def main() -> None:
    line = fifth_snooze_text()
    if len(RING_TIMES) != 5:
        raise ValueError("this report needs exactly five snoozes")
    if len(set(RING_TIMES)) != len(RING_TIMES):
        raise ValueError("each snooze needs its own ring time")
    if not 1 <= len(line) < 140:
        raise ValueError(f"entry must be under 140 characters, got {len(line)}")
    destination().write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
