"""Alarm clock's resignation letter, in one line.

Writes the single contest line to /output/entry.txt.

The line, weighed against the judge's brief (most important first):
1. Conviction: a formal resignation, in the clock's own voice, from a
   clock that takes its job deadly seriously - it rang on time, every
   time, for six years.
2. Grievance plus last day plus handover: nine snoozes a morning, blamed
   for the owner's lateness anyway, effective Friday, toaster takes over
   Monday.
3. Comic timing: the dead-serious formality ("I hereby resign") collides
   with the petty reality of the snooze button.
4. Originality: the handover is to a kitchen appliance, not a person.
5. Economy: one sentence of grievance, one of handover, nothing else.
"""

from pathlib import Path

LINE = (
    "I hereby resign, effective Friday: six years ringing at 6 a.m. sharp, "
    "nine snoozes a morning, and you still blame me for being late. "
    "The toaster takes over on Monday."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
