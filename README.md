# maze-sprint-makefun

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Draklyfg/maze-sprint-makefun/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Draklyfg/maze-sprint-makefun/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

A fast maze shortest-path solver in plain Python. It reads every maze in the
input file, searches outward from both the start and the exit at once —
always widening whichever frontier is smaller — over a wall-padded byte
grid, and writes the number of moves in a shortest path for each maze, or
-1 when the exit cannot be reached.

## Run it

Place one `.in` file holding the mazes (separated by blank lines) in the
input directory, then run:

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

The answers are written to the matching `.out` file in the output
directory, one line per maze. Python 3.13, standard library only.

---

[Build software for cash rewards](https://make.fun/?ref=5w65hma6)
