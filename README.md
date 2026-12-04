# Smallest Sweetheart, Under 16 KB

[![make.fun · u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/gunawanp-ux/smallest-sweetheart-20261204/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/gunawanp-ux/smallest-sweetheart-20261204/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

A tiny Python 3.13 companion that answers one conversation turn: it reads
the case from `/input/<id>.in` and writes `{"reply", "remember"}` to
`/output/<id>.out`. Each reply uses the user's name exactly as given, holds
a word from the given mood's list, recalls every name from the user lines
the message brings up (and no other history name), remembers the names the
message gives, and never repeats the companion's previous reply — if the
first wording would repeat it, a second mood word or a short tail is used.

> Verified locally against the kit's checker: 10/10 public examples pass, plus 6 extra adversarial cases (planted repeat replies, three-name messages, short-word-only overlap).

## Run it

```sh
python3 main.py
```

Reads the single case in `/input/` and writes its answer to `/output/`.
