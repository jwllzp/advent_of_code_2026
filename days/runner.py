from collections.abc import Callable
from pathlib import Path

INPUTS = Path(__file__).parent.parent / "inputs"


def run(
    file: str,
    *parts: Callable[[str], object],
) -> None:
    """Run each part on its input file (inputs/dXXpYY.txt), skipping unimplemented parts."""
    day = Path(file).stem
    for n, part in enumerate(parts, start=1):
        try:
            answer = part((INPUTS / f"{day}.txt").read_text())
        except NotImplementedError:
            print(f"Part {n}: not implemented")
        else:
            print(f"Part {n}:", answer)
