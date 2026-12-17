"""Add a trailing comma after the last parameter of every function definition.

Run before `ruff format`: ruff's magic trailing comma then puts each parameter
on its own line, regardless of line length.
"""

import ast
import sys


def last_param_end(
    args: ast.arguments,
) -> tuple[int, int] | None:
    nodes = [
        *args.posonlyargs,
        *args.args,
        args.vararg,
        *args.kwonlyargs,
        args.kwarg,
        *args.defaults,
        *args.kw_defaults,
    ]
    ends = []
    for node in nodes:
        if node is None:
            continue
        ends.append((node.end_lineno, node.end_col_offset))
        if isinstance(node, ast.arg) and node.annotation:
            ends.append((node.annotation.end_lineno, node.annotation.end_col_offset))
    return max(ends) if ends else None


def fix_file(
    path: str,
) -> bool:
    with open(path) as f:
        src = f.read()
    lines = src.splitlines(keepends=True)
    ends = [
        end
        for node in ast.walk(ast.parse(src, path))
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        and (end := last_param_end(node.args))
    ]
    changed = False
    for lineno, col in sorted(ends, reverse=True):
        line = lines[lineno - 1]
        if not line[col:].lstrip().startswith(","):
            lines[lineno - 1] = line[:col] + "," + line[col:]
            changed = True
    if changed:
        with open(path, "w") as f:
            f.write("".join(lines))
    return changed


def main(
    paths: list[str],
) -> int:
    changed = [p for p in paths if fix_file(p)]
    for p in changed:
        print(f"exploded params in {p}")
    return 1 if changed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
