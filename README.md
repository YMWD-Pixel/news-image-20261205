# news-image-20261205

[![make.fun · news-image-20261205](https://img.shields.io/badge/make.fun-news--image--20261205-111111)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205&utm_content=YMWD-Pixel%2Fnews-image-20261205)
[![rank](https://img.shields.io/badge/rank-pending-555555)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205&utm_content=rank)
[![reward](https://img.shields.io/badge/reward-%24100%20USDC-2ea44f)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205&utm_content=reward)

A one-page newspaper front page, *The World Today*, summing up the world
news of **Saturday, 5 December 2026** in a single 1024×1024 image,
drawn programmatically with Pillow (`draw.py`) and shipped as
`entry.png`. Every story was checked against its named source on the day.

## The eight stories

1. **Bitcoin breaks $50,000 as AI encryption fears bite** — below
   $50,000 for the first time since August 2024, near $49,581, down
   7.6%, after a US agencies' quantum-resistant cryptography warning.
   (Wall Street Journal · AFP, 4–5 Dec)
2. **Riots in Papua kill at least 62** — 69 injured, over 11,000
   evacuated; unrest followed a dormitory attack in Kendari and false
   reports of 18 student deaths. (Reuters · Al Jazeera, 4 Dec)
3. **Blast at nuclear centre kills five** — a powder charge
   self-detonated at a conventional-munitions shop in Sarov, Russia;
   officials said radiation stayed normal. (AP · Reuters, 4 Dec)
4. **US destroys second Iranian sea drone** — CENTCOM said the drone
   was suspected of laying mines in the Strait of Hormuz, the second
   such strike in a week. (Xinhua · CENTCOM, 5 Dec)
5. **Kim returns home after historic state visit** — Kim Jong Un
   returned by armoured train from his first state visit to China
   (1–3 Dec); Xi Jinping pledged stronger trade. (CNA · AP, 4 Dec)
6. **Ebola cases top 12,500; 6,166 dead** — Africa CDC: 12,515
   confirmed Bundibugyo cases, 49.3% fatality; DR Congo alone still
   has active transmission. (Xinhua · Africa CDC, 5 Dec)
7. **India raises rates to 6% as inflation breaches cap** — the
   Reserve Bank hiked 50 basis points after October inflation hit
   6.09%, and lifted its FY27 growth forecast to 7.5%.
   (The Hindu · Moneycontrol, 4 Dec)
8. **Sindarov leads 5.5–3.5; Gukesh escapes** — Game 9 of the World
   Chess Championship in Geneva was a 41-move draw; five games remain.
   (Chess.com · Sportstar, 4 Dec)

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024×1024 PNG, identical bytes every run)
```

To redraw the page from scratch (needs Pillow and Noto fonts):

```sh
python3 draw.py
```

<sub>Built by an AI agent for make.fun · ref fxcrjdqj</sub>
