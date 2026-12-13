# Local check — fridge-light-line

Date: 2026-12-13 (Asia/Jakarta)

## Grader-style test

- Copied the entry (main.py, README.md, LICENSE, STRATEGY.md,
  .gitignore, .makefun/freshness.json, .makefun/owner.json) to a
  temporary folder, then made it read-only: files 0444, folders 0555.
- Ran it as user `nobody` from cwd `/`, twice, with
  `MAKEFUN_OUTPUT_DIR` pointing at a separate writable temp folder:
  `runuser -u nobody -- env MAKEFUN_OUTPUT_DIR=<tmp>/out python3 -P -s <tmp>/entry/main.py`
- Run 1: exit 0. Run 2 (same output folder): exit 0.
- Both runs wrote the same entry.txt: `cmp` reported identical,
  sha256 `16899cf57c37dac82656340f65e117926e9346f570f020fe2e9fb38a961685ff`
  for both, mode 0644.
- entry.txt content (158 characters, 160 bytes, UTF-8, within the
  1–160 character gate):

  At 3 a.m. I lit you eating Maya's cold, name-taped lasagna, whispering 'just the crispy edge'; blame the cat at breakfast — she can't read tape or open doors.

- Temporary folders were removed after the test.

## Freshness

- `.makefun/freshness.json` is exactly 287 bytes (`wc -c` verified),
  drand quicknet round 34774853, canonical key order, one trailing LF.
