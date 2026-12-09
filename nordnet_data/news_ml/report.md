# Nyhets-ML: paper trading-backtest

Generert 2026-12-09T02:07 UTC · 120 aksjer · 39345 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-07

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +34.0 % | +35.6 % | +80.1 % |
| Årlig (CAGR) | +6.0 % | +6.3 % | +12.4 % |
| Største fall | -39.5 % | -5.8 % | -16.1 % |
| Sharpe | 0.41 | 1.01 | 0.89 |
| Handler | 982 | 59 | – |
| Treffrate | +49.9 % | +55.9 % | – |

**Tilfeldighetstest:** 39.0 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +22.0 %).

**AUC ut-av-utvalget:** 0.501 (0,50 = mynt­kast) · **IC:** 0.019 (t = 4.9)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Kursreaksjon på forrige rapport: +0.0058
- Omsetning (log): +0.0054
- OSEBX volatilitet: +0.0041
- Rang volatilitet: +0.0036
- Avkastning 5 d: +0.0025
- Rang avkastning 20 d: +0.0024
- Avkastning 120 d: +0.0022
- Tilbakekjøp 90 d: +0.0019
- Rang avkastning 60 d: +0.0013
- Guiding/oppdatering 30 d: +0.0013

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-07 (71 handelsdager, 61 med fasit = ca. 6.1 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.005 | -0.066 | 0.068 |
| Forum-oppmerksomhet mot normalt | 0.0 | -0.015 | 0.656 |
| Sentiment 5 d | 0.047 | -0.002 | 0.952 |
| Sentiment 20 d | 0.022 | 0.045 | 0.27 |
| Stemningen snur (5 d mot 20 d) | 0.047 | -0.008 | 0.804 |
| Forum positivt mens kursen faller | None | 0.019 | 0.538 |
| Andel nyhet/analyse-innlegg | 0.019 | -0.02 | 0.506 |
| Modellscore (uten forum) | -0.091 | -0.02 | 0.58 |
| Kombinert (modell + forum) | -0.187 | -0.008 | 0.826 |

Paper trading i perioden: modell alene -1.4 % (49 handler), modell + forum +7.5 % (51 handler), OSEBX +1.2 %. Tilfeldig median -1.0 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
