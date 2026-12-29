# Nyhets-ML: paper trading-backtest

Generert 2026-12-29T22:25 UTC · 120 aksjer · 39676 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-29

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +11.0 % | +8.0 % | +84.2 % |
| Årlig (CAGR) | +2.1 % | +1.5 % | +12.8 % |
| Største fall | -31.9 % | -5.7 % | -16.1 % |
| Sharpe | 0.20 | 0.45 | 0.91 |
| Handler | 984 | 56 | – |
| Treffrate | +50.5 % | +55.4 % | – |

**Tilfeldighetstest:** 68.3 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +28.1 %).

**AUC ut-av-utvalget:** 0.501 (0,50 = mynt­kast) · **IC:** 0.014 (t = 3.8)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Kursreaksjon på forrige rapport: +0.0063
- Avkastning 120 d: +0.0041
- Kursreaksjon på kontrakter 90 d: +0.0039
- Rang volatilitet: +0.0034
- OSEBX volatilitet: +0.0028
- Rang avkastning 60 d: +0.0027
- Avkastning 60 d: +0.0025
- Omsetning (log): +0.0020
- Avkastning 5 d: +0.0015
- Tilbakekjøp 90 d: +0.0014

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-29 (85 handelsdager, 75 med fasit = ca. 7.5 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.015 | -0.045 | 0.226 |
| Forum-oppmerksomhet mot normalt | 0.003 | -0.028 | 0.318 |
| Sentiment 5 d | 0.047 | 0.024 | 0.398 |
| Sentiment 20 d | 0.023 | 0.075 | 0.03 |
| Stemningen snur (5 d mot 20 d) | 0.047 | -0.003 | 0.908 |
| Forum positivt mens kursen faller | None | 0.035 | 0.2 |
| Andel nyhet/analyse-innlegg | 0.021 | -0.008 | 0.75 |
| Modellscore (uten forum) | -0.102 | -0.04 | 0.224 |
| Kombinert (modell + forum) | -0.194 | -0.015 | 0.59 |

Paper trading i perioden: modell alene -3.6 % (59 handler), modell + forum -6.5 % (64 handler), OSEBX +3.5 %. Tilfeldig median +4.0 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
