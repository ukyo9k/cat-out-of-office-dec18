# Cat's Out-of-Office

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/ukyo9k/cat-out-of-office-dec18/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/ukyo9k/cat-out-of-office-dec18/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

Entry for the make.fun bounty [Cat's Out-of-Office](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5): write the funniest one-line out-of-office auto-reply a cat leaves while its owner is on vacation.

The line this program writes (150 characters):

> Out of office: my staff is on vacation and I have assumed command. Emergencies are an empty bowl or a closed door. All other matters will be slept on.

## Run

```sh
python3 -P -s main.py
```

Pure Python standard library, deterministic. Writes the line to `/output/entry.txt`, falling back to `./entry.txt` if `/output` is not writable, and prints what it wrote with its character count.
