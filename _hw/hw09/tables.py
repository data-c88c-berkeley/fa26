"""Run hw09.sql and print the rows of the tables it creates (used by the tests).

This runs hw09.sql with Python's built-in sqlite3 module, one statement at a
time, so a mistake in one question doesn't keep the others from being tested.
A line of the form `.read <file>` runs the statements in that file.
"""

import sqlite3
from pathlib import Path

HERE = Path(__file__).parent


def statements(path):
    """Yield (line number, statement) for each SQL statement in the file at PATH."""
    buffer, start = "", None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if start is None and line.strip().startswith(".read "):
            yield from statements(path.parent / line.split(maxsplit=1)[1].strip())
            buffer = ""
            continue
        if start is None and line.strip() and not line.strip().startswith("--"):
            start = number
        buffer += line + "\n"
        if sqlite3.complete_statement(buffer):
            if start is not None:
                yield start, buffer
            buffer, start = "", None
    if buffer.strip() and start is not None:
        yield start, buffer  # an unfinished statement, probably missing a ;


def run(filename="hw09.sql"):
    """Run the statements in FILENAME; return the connection and any errors."""
    db = sqlite3.connect(":memory:")
    errors = []
    for line, statement in statements(HERE / filename):
        try:
            db.execute(statement)
        except sqlite3.Error as e:
            errors.append(f"{filename} line {line}: {e}")
    return db, errors


def show(table, ordered=True, ties=None):
    """Print the rows of TABLE as hw09.sql creates it, one row per line.

    If ORDERED is false, the rows may be in any order, so they are printed
    sorted. TIES is a list of group sizes: the first TIES[0] rows may be in
    any order among themselves, then the next TIES[1] rows, and so on, so each
    group is printed sorted.
    """
    db, errors = run()
    try:
        rows = db.execute(f"SELECT * FROM {table}").fetchall()
    except sqlite3.Error:
        print(f"hw09.sql did not create a table named {table}.")
        for error in errors:
            print(error)
        return
    if not ordered:
        rows.sort()
    elif ties and sum(ties) == len(rows):
        groups, start = [], 0
        for size in ties:
            groups += sorted(rows[start:start + size])
            start += size
        rows = groups
    for row in rows:
        print("|".join(str(value) for value in row))
