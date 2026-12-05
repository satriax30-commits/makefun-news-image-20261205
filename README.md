# Saturday 5 December 2026 — 47 dated stories, 10 regions: Reko Diq hostages seized, Bitcoin under $50,000, Fort Hood execution today

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/satriax30-commits/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/satriax30-commits/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A dense editorial broadsheet front page — "The World in One Day" — that sums up Saturday 5 December 2026 in a single 1024x1024 image. It carries 47 dated, audited world stories across 10 regions and 19 fields: BLA gunmen seize 3–4 hostages at Barrick's Reko Diq copper-gold camp in Balochistan — the provincial government blames BLA-linked militants — as security forces move to free them; Bitcoin falls under $50,000, its lowest since August 2024, as quantum-encryption fears deepen the crypto sell-off; Fort Hood shooter Nidal Hasan is due to die by firing squad at 1pm CT, the US military's first execution since 1961; Ukraine hits Russia's Sverdlov explosives plant, the Temryuk port and a military-intelligence centre overnight; Nvidia misses its 10-Q deadline and falls 7.8% to $138.81 as its board probes Jensen Huang; John Bolton is sentenced to six months plus a $2.25 million fine; a leaflet plane over Havana draws Cuba's "flagrant violation" condemnation; the Gaza stabilisation force is set to deploy 500 troops within 60 days; plus India (the RBI lifts its repo rate 50bps to 6%, four cheetah cubs are born at Kuno taking the total to 66, Parliament clears the delimitation and women's-quota bills), sport (Andhra and Baroda reach the Syed Mushtaq Ali final, Gukesh draws Game 9 in 41 moves), and culture (Eetha opens at Rs 5.53 crore, World Soil Day and International Volunteer Day). The page is built from a masthead naming the day, three lead headlines, a schematic world-map strip marking the day's datelines, a story grid grouped by region with a count on every block, a UTC timeline of the day's first wires (00:14–19:00 UTC), and a date-check footer. Every story happened, or was first reported, on 5 December 2026 in some timezone, drawn from wire services and national press as reported that day, with sources and status on every story and no speculation shown as fact. Version v1.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) validates the shipped `entry.png` — PNG signature, dimensions at most 1024x1024, size at most 1 MiB, the CRC of every PNG chunk, and a full inflate of the IDAT payload against the IHDR geometry — then copies it to `$MAKEFUN_OUTPUT_DIR` (default `/output`). Both runs write byte-identical output. `draw_poster.py` (Python 3 + Pillow, deterministic) is the script that drew `entry.png`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=kssgyf66&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
