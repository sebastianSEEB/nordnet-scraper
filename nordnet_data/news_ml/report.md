# Nyhets-ML: paper trading-backtest

Generert 2026-12-04T23:31 UTC · 120 aksjer · 39311 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-03

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +29.7 % | +35.6 % | +78.7 % |
| Årlig (CAGR) | +5.3 % | +6.3 % | +12.3 % |
| Største fall | -31.7 % | -5.8 % | -16.1 % |
| Sharpe | 0.37 | 1.01 | 0.88 |
| Handler | 984 | 59 | – |
| Treffrate | +49.4 % | +55.9 % | – |

**Tilfeldighetstest:** 38.0 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +17.1 %).

**AUC ut-av-utvalget:** 0.500 (0,50 = mynt­kast) · **IC:** 0.017 (t = 4.5)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Omsetning (log): +0.0049
- Rang volatilitet: +0.0036
- OSEBX volatilitet: +0.0036
- Avkastning 120 d: +0.0031
- Kursreaksjon på forrige rapport: +0.0028
- Rang avkastning 60 d: +0.0027
- Avkastning 5 d: +0.0018
- Kursreaksjon på kontrakter 90 d: +0.0017
- Tilbakekjøp 90 d: +0.0014
- Rang avkastning 20 d: +0.0012

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-03 (69 handelsdager, 59 med fasit = ca. 5.9 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.011 | -0.071 | 0.058 |
| Forum-oppmerksomhet mot normalt | 0.003 | -0.017 | 0.598 |
| Sentiment 5 d | 0.048 | -0.001 | 0.976 |
| Sentiment 20 d | 0.021 | 0.043 | 0.294 |
| Stemningen snur (5 d mot 20 d) | 0.05 | -0.005 | 0.882 |
| Forum positivt mens kursen faller | None | 0.022 | 0.464 |
| Andel nyhet/analyse-innlegg | 0.022 | -0.02 | 0.504 |
| Modellscore (uten forum) | -0.092 | -0.003 | 0.926 |
| Kombinert (modell + forum) | -0.189 | 0.009 | 0.78 |

Paper trading i perioden: modell alene -4.1 % (48 handler), modell + forum -9.2 % (48 handler), OSEBX +0.3 %. Tilfeldig median -1.1 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
