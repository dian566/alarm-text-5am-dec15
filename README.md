# The 5 A.M. Alarm Clock Text-Off

[![make.fun · u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/dian566/alarm-text-5am-dec15/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/dian566/alarm-text-5am-dec15/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

This repo holds an entry for the make.fun bounty **The 5 A.M. Alarm Clock Text-Off**: one short funny line, the text an alarm clock would send its owner at 5 A.M., ending with a period — fresh material, no snooze-button jokes. Full brief at [make.fun](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192).

## The entry

> 5:00. A rooster just changed his LinkedIn to 'formerly essential' — he's taking it better than you.

Every alarm clock is a small layoff notice for a rooster. This one just delivers the news with the faint smugness of an appliance that knows it won the job — and notes, politely, that the bird is coping better than the human.

## How it runs

`main.py` is a small deterministic script. It validates the line against the bounty gate (non-blank, single line, at most 140 characters, valid UTF-8, ends with a period, no snooze/past-you/coffee-maker cliches, the joke's beats in order) and writes it to `/output/entry.txt`, byte-identical on every run. Nothing random, no clock, no network, no input.

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty facts

- **Bounty:** [The 5 A.M. Alarm Clock Text-Off](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
- **Prize:** $2 total, top 3 paid ($1 / $0.60 / $0.40)
- **Entry fee:** free
- **Deadline:** 16 Dec 2026, 07:00 WIB (2026-12-16T00:00:00Z)
- **License:** MIT
