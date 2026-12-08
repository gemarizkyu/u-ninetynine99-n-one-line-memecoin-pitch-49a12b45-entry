"""One-line memecoin pitch: SnoozeCoin ($SNOOZE).

Writes a single original one-line pitch for an invented memecoin to
/output/entry.txt. Deterministic: no clock, no randomness, no network,
no model calls. The line is one sentence, inside the 1-160 gate.
"""

from pathlib import Path

NAME = "SnoozeCoin"
TICKER = "$SNOOZE"
CLAIM = "the only asset that compounds while you sleep"
# A phone snooze buys nine minutes, so the coin grows in nine-minute
# naps: the hook is the payoff, and it is also the whole use case.
HOOK = "nine minutes at a time, forever"
EM_DASH = "\u2014"


def build_pitch() -> str:
    """Assemble the single pitch line from its parts.

    Setup names the invented coin and its ticker, so the name and the
    pitch need each other. The claim reads like a real pitch delivered
    with a straight face (an asset that compounds), and the hook pays
    it off in one beat: a snooze button buys nine minutes, so the coin
    grows in nine-minute naps, forever.
    """
    return f"{NAME} ({TICKER}): {CLAIM} {EM_DASH} {HOOK}."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = (output_dir / "entry.txt").resolve()
    # Refuse to write outside the intended output directory.
    if output_path.parent != output_dir.resolve():
        raise ValueError("unsafe output path")
    line = build_pitch()
    if not 1 <= len(line) <= 160:
        raise ValueError(f"pitch must be 1-160 characters, got {len(line)}")
    if line != line.strip() or not line.strip():
        raise ValueError("pitch must not be only whitespace")
    output_path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
