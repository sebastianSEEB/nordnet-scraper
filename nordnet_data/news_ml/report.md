# Nyhets-ML: paper trading-backtest

Generert 2026-12-17T20:49 UTC · 120 aksjer · 39553 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-17

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +31.0 % | +35.6 % | +74.5 % |
| Årlig (CAGR) | +5.5 % | +6.2 % | +11.7 % |
| Største fall | -41.3 % | -5.8 % | -16.1 % |
| Sharpe | 0.39 | 1.00 | 0.84 |
| Handler | 984 | 59 | – |
| Treffrate | +50.9 % | +55.9 % | – |

**Tilfeldighetstest:** 43.0 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +24.9 %).

**AUC ut-av-utvalget:** 0.501 (0,50 = mynt­kast) · **IC:** 0.017 (t = 4.4)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Avkastning 120 d: +0.0051
- OSEBX volatilitet: +0.0051
- Omsetning (log): +0.0037
- Rang avkastning 60 d: +0.0037
- Avkastning 60 d: +0.0030
- Tilbakekjøp 90 d: +0.0024
- Rang volatilitet: +0.0018
- Innsidekjøp 90 d: +0.0014
- Avkastning 5 d: +0.0012
- Kontraktsverdi siden rapport / markedsverdi: +0.0010

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-17 (79 handelsdager, 69 med fasit = ca. 6.9 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.005 | -0.054 | 0.12 |
| Forum-oppmerksomhet mot normalt | -0.002 | -0.026 | 0.364 |
| Sentiment 5 d | 0.049 | 0.013 | 0.678 |
| Sentiment 20 d | 0.026 | 0.061 | 0.116 |
| Stemningen snur (5 d mot 20 d) | 0.044 | -0.003 | 0.934 |
| Forum positivt mens kursen faller | None | 0.025 | 0.394 |
| Andel nyhet/analyse-innlegg | 0.016 | -0.017 | 0.554 |
| Modellscore (uten forum) | -0.091 | -0.015 | 0.672 |
| Kombinert (modell + forum) | -0.183 | -0.002 | 0.954 |

Paper trading i perioden: modell alene -8.9 % (54 handler), modell + forum -6.7 % (56 handler), OSEBX -2.0 %. Tilfeldig median -0.5 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
