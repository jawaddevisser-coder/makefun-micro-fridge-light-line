"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line, spoken by the fridge light, to entry.txt.
The line names the leftover, the mumbled excuse, and who
gets blamed at breakfast, then turns on the final clause.
"""

import os

# The fridge light is the witness, so it speaks in first person.
# Maya's name-taped lasagna makes the theft specific, the crispy
# edge is the sort of excuse mumbled mid-bite, and the cat is a
# hopeless suspect: she cannot read the tape or open the door.
LINE = (
    "At 3 a.m. I lit you eating Maya's cold, name-taped lasagna, "
    "whispering 'just the crispy edge'; blame the cat at "
    "breakfast \u2014 she can't read tape or open doors."
)


def candidate_dirs():
    """Yield output folders in priority order, without duplicates.

    The grader points MAKEFUN_OUTPUT_DIR at its writable output
    folder. Locally that variable may be unset, so fall back to
    /output, and finally to the folder holding this script so a
    plain local run still leaves a visible entry.txt behind.
    """
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    for folder in (env_dir, "/output", script_dir):
        if folder and folder not in seen:
            seen.append(folder)
    return seen


def write_line():
    """Write LINE to the first candidate folder that accepts it.

    Each attempt is isolated: a read-only or missing folder
    raises OSError, which is swallowed so the next candidate
    gets its chance. The output folder itself is never removed
    or replaced; only entry.txt inside it is created/truncated,
    and its mode is pinned to 0644 for the grader to read.
    Returns True once a write lands, False if every candidate
    refused (the caller still exits cleanly either way).
    """
    payload = LINE.encode("utf-8")
    for folder in candidate_dirs():
        target = os.path.join(folder, "entry.txt")
        try:
            os.makedirs(folder, exist_ok=True)
            with open(target, "wb") as handle:
                handle.write(payload)
            os.chmod(target, 0o644)
        except OSError:
            continue
        return True
    return False


def main():
    write_line()
    print(LINE)


if __name__ == "__main__":
    main()
