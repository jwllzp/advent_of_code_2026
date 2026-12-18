"""Run every day's solutions on its input and print a table of answers and timings."""

import importlib
import time
from pathlib import Path

ROOT = Path(__file__).parent.parent
INPUTS = ROOT / "inputs"
DAYS = sorted(p.stem for p in (ROOT / "days").glob("d[0-9][0-9].py"))

DIM = "\033[2m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
BOLD = "\033[1m"
RESET = "\033[0m"


def run_part(
    part,
    text: str,
) -> tuple[str, str, float]:
    """Return (answer, color, seconds) for one part."""
    start = time.perf_counter()
    try:
        answer = part(text)
    except NotImplementedError:
        return "not implemented", DIM, 0.0
    except Exception as e:
        return f"{type(e).__name__}: {e}"[:40], RED, time.perf_counter() - start
    return str(answer), GREEN, time.perf_counter() - start


def fmt_time(
    seconds: float,
) -> str:
    if seconds == 0:
        return ""
    if seconds < 1:
        return f"{seconds * 1000:.1f} ms"
    return f"{seconds:.2f} s"


def main():
    rows = []
    total = 0.0
    for day in DAYS:
        module = importlib.import_module(f"days.{day}")
        input_file = INPUTS / f"{day}.txt"
        text = input_file.read_text() if input_file.exists() else ""
        cells = []
        for name in ("part1", "part2"):
            if not text.strip():
                cells.append(("no input", YELLOW, 0.0))
            else:
                cells.append(run_part(getattr(module, name), text))
        total += sum(c[2] for c in cells)
        rows.append((day, cells))

    answer_w = max(15, *(len(c[0]) for _, cells in rows for c in cells))
    time_w = 9
    header = (
        f"{'Day':<5}"
        f"{'Part 1':<{answer_w}}  {'Time':>{time_w}}   "
        f"{'Part 2':<{answer_w}}  {'Time':>{time_w}}"
    )
    print(BOLD + header + RESET)
    print("─" * len(header))
    for day, cells in rows:
        line = f"{day:<5}"
        for i, (answer, color, secs) in enumerate(cells):
            sep = "   " if i == 0 else ""
            line += (
                f"{color}{answer:<{answer_w}}{RESET}  "
                f"{DIM}{fmt_time(secs):>{time_w}}{RESET}{sep}"
            )
        print(line)
    print("─" * len(header))
    print(f"{BOLD}Total time: {fmt_time(total) or '0 ms'}{RESET}")


if __name__ == "__main__":
    main()
