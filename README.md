# 5 December 2026 world news in one image

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/VAHTEDS/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/VAHTEDS/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the make.fun competition `news-image-20261205`
("Sum up 5 December's world news in one image").
See the bounty: https://make.fun/bounty/news-image-20261205

## What it is

`main.py` (Python 3 standard library only, no network, no packages)
draws one infographic PNG, 683x1024 pixels, summing up Saturday
5 December 2026 in six stories. It uses a hand-built 5x7 bitmap font
and a hand-rolled PNG encoder, so the output is byte-identical on
every run.

## How to run

```sh
python3 main.py
```

Writes `output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png` when
that variable is set, as the grader does).

## The six stories

All six happened, or were first reported, on Saturday 5 December 2026.
Each was checked against at least two independent outlets.

1. **Russian strikes kill 12 in Ukraine** — Ballistic missiles hit Kyiv
   and the Kaniv dam on the Dnipro; Russia fired 123 drones and 25 cruise
   missiles overnight. Sources: Reuters (via Moneycontrol),
   https://www.moneycontrol.com/world/at-least-12-killed-in-russian-attacks-across-ukraine-kyiv-kaniv-dam-targeted-article-14096869.html ;
   Arab News,
   https://www.arabnews.com/world/four-killed-by-russian-attacks-on-ukraine-key-dam-targeted-3015360
2. **Siege ends at Reko Diq mine, Pakistan** — Gunmen stormed the
   copper-gold mine in Balochistan; eight hostages died, all seven gunmen
   were killed, and more than 1,000 workers were rescued. Sources:
   Al Jazeera,
   https://www.aljazeera.com/amp/news-analysis/2026/12/5/reko-diq-attack-can-pakistan-protect-its-biggest-mining-bet ;
   Dawn, https://www.dawn.com/news/2049360
3. **Tunnel fire kills 26 in China** — A truck caught fire in the Jikeng
   tunnel in Fujian, trapping a bus behind it; all 26 killed were
   passengers on the bus. Sources: Al Jazeera,
   https://www.aljazeera.com/news/2026/12/5/fire-breaks-out-in-chinese-traffic-tunnel-kills-26 ;
   Associated Press (via KRVS),
   https://www.krvs.org/npr-news/2026-12-06/fire-breaks-out-in-chinese-traffic-tunnel-killing-26
4. **Fort Hood shooter executed, USA** — The first U.S. military
   execution in 65 years: Nidal Hasan, who killed 13 at Fort Hood in
   2009, was shot by a firing squad in Texas. Sources: Associated Press
   (via WVLT),
   https://www.wvlt.tv/2026/12/05/army-firing-squad-set-execute-nidal-hasan-fatally-shooting-13-fort-hood/ ;
   CNN, https://www.cnn.com/2026/12/05/us/fort-hood-shooter-nidal-hasan-execution-ruling
5. **Gambia votes for president** — Voters cast marbles into drums to
   pick a president; Adama Barrow seeks a third term against six rivals;
   results due Sunday. Sources: Al Jazeera,
   https://www.aljazeera.com/amp/news/2026/12/5/polls-close-in-the-gambia-as-adama-barrow-seeks-third-term ;
   Associated Press (via Bastille Post),
   https://www.bastillepost.com/global/article/6427164-gambians-are-voting-with-marbles-for-the-next-president-with-incumbent-barrow-seeking-a-3rd-term
6. **Three tankers hit off UAE** — Unknown projectiles hit three tankers
   near Fujairah in two days; three crew were hurt; all 33 aboard the
   Indian tanker Desh Viraat are safe. Sources: AFP (via Gulf Times),
   https://www.gulf-times.com/article/739576/region/three-tankers-attacked-off-uae-maritime-agencies/amp ;
   UKMTO (via Herald Business),
   https://biz.heraldcorp.com/article/10960159

## Verification

- `python3 main.py` run three times (twice with different
  `MAKEFUN_OUTPUT_DIR` values): identical output every time.
- `entry.png`: 683x1024, 15,971 bytes, sha256
  `229436a925600aa008c5bcd5099168f00f0996084388c4b196ddc8c1f89f4ddd`.

## License

MIT — see LICENSE.
