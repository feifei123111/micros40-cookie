"""Last-cookie excuse for a make.fun micro.

Candidates I weighed before settling:
  1. The plate looked so empty I thought the cookie was asking for help.
  2. I was testing whether it was stale, and the test required the whole thing.
  3. It fell toward my mouth during a minor gravity emergency.
  4. The milk was already poured; abandoning the cookie felt wasteful.
  5. Santa told me in a dream to leave no evidence behind.
  6. It was lonely, the milk was getting warm, and Santa has enough
     problems without a custody battle over one cookie.

Number six wins because it stacks three escalating excuses, keeps the
scene cosy and family-friendly, names no brand, and lands on a custody
battle — a much bigger drama than one missing biscuit deserves.
"""

import os
from pathlib import Path

EXCUSE = (
    "It was lonely, the milk was getting warm, and Santa already has enough "
    "problems without a custody battle over it."
)


def main() -> None:
    assert "\n" not in EXCUSE, "must stay a single line"
    assert len(EXCUSE) <= 120, f"over the cap at {len(EXCUSE)} chars"
    assert EXCUSE.endswith("."), "excuse should finish cleanly"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(f"{len(EXCUSE)} chars: {EXCUSE}")


if __name__ == "__main__":
    main()
