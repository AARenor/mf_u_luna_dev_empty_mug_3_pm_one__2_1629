# Empty mug, 3 PM

A small Python 3.13 program that writes one short text for the make.fun bounty. It uses only the standard library and performs no network access.

## Run

From the repository root:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`OUTPUT_DIR=out python3 main.py` is also accepted when `MAKEFUN_OUTPUT_DIR` is unset. If neither variable is set, the program uses `/output`. It creates the destination directory when needed.

The program writes `entry.txt` in the selected directory, so the command above produces `out/entry.txt`. The file is encoded as UTF-8 and has no trailing newline. The character count is printed to standard error.

## Badges

[![make.fun · u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/AARenor/mf_u_luna_dev_empty_mug_3_pm_one__2_1629/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/AARenor/mf_u_luna_dev_empty_mug_3_pm_one__2_1629/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
