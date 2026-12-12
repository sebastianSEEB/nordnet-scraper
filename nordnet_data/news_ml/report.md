# Nyhets-ML: paper trading-backtest

Generert 2026-12-12T08:29 UTC · 120 aksjer · 39426 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-10

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +33.3 % | +35.6 % | +79.3 % |
| Årlig (CAGR) | +5.9 % | +6.2 % | +12.3 % |
| Største fall | -33.7 % | -5.8 % | -16.1 % |
| Sharpe | 0.41 | 1.01 | 0.89 |
| Handler | 981 | 59 | – |
| Treffrate | +51.4 % | +55.9 % | – |

**Tilfeldighetstest:** 37.7 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +23.0 %).

**AUC ut-av-utvalget:** 0.500 (0,50 = mynt­kast) · **IC:** 0.015 (t = 3.9)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Kursreaksjon på forrige rapport: +0.0041
- Omsetning (log): +0.0040
- Avkastning 5 d: +0.0021
- OSEBX volatilitet: +0.0019
- Avkastning 120 d: +0.0019
- Kursreaksjon på kontrakter 90 d: +0.0019
- Rang volatilitet: +0.0017
- Rang avkastning 60 d: +0.0013
- Tilbakekjøp 90 d: +0.0013
- Avkastning 60 d: +0.0011

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-10 (74 handelsdager, 64 med fasit = ca. 6.4 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.008 | -0.054 | 0.136 |
| Forum-oppmerksomhet mot normalt | -0.001 | -0.012 | 0.72 |
| Sentiment 5 d | 0.05 | 0.001 | 0.978 |
| Sentiment 20 d | 0.022 | 0.052 | 0.204 |
| Stemningen snur (5 d mot 20 d) | 0.048 | -0.009 | 0.8 |
| Forum positivt mens kursen faller | None | 0.021 | 0.498 |
| Andel nyhet/analyse-innlegg | 0.018 | -0.015 | 0.61 |
| Modellscore (uten forum) | -0.091 | -0.035 | 0.34 |
| Kombinert (modell + forum) | -0.185 | -0.02 | 0.526 |

Paper trading i perioden: modell alene -1.0 % (52 handler), modell + forum +8.0 % (56 handler), OSEBX +0.7 %. Tilfeldig median -0.3 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
