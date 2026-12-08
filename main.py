"""BTC Tomorrow call writer.

Writes tomorrow's one-thesis Bitcoin call to /output/entry.txt.
The call is fixed at build time from the live market snapshot taken
on 2026-12-08 00:30 UTC: BTC ~$47,200, 24h range $45,875-$48,653,
up ~1.7% on the day after sweeping the low and bouncing.
Pure standard library, deterministic: the same bytes every run.
"""

import os

CALL = (
    "Bitcoin pushes higher tomorrow toward $48,650 as buyers defend "
    "the $45,875 sweep low and the bounce carries into a retest of "
    "the 24-hour high. The call is dead on a daily close below $45,800."
)


def main():
    assert 1 <= len(CALL) <= 400, "call must fit the 1-400 char gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")
    print("wrote", path, len(CALL), "chars")


if __name__ == "__main__":
    main()
