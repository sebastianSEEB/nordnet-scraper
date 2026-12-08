# Nyhets-ML: paper trading-backtest

Generert 2026-12-08T05:23 UTC · 120 aksjer · 39323 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-04

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +39.8 % | +35.6 % | +78.8 % |
| Årlig (CAGR) | +6.9 % | +6.3 % | +12.3 % |
| Største fall | -29.8 % | -5.8 % | -16.1 % |
| Sharpe | 0.46 | 1.01 | 0.88 |
| Handler | 983 | 59 | – |
| Treffrate | +50.4 % | +55.9 % | – |

**Tilfeldighetstest:** 23.7 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +16.0 %).

**AUC ut-av-utvalget:** 0.501 (0,50 = mynt­kast) · **IC:** 0.019 (t = 4.9)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Omsetning (log): +0.0055
- OSEBX volatilitet: +0.0054
- Kursreaksjon på forrige rapport: +0.0051
- Rang volatilitet: +0.0039
- Avkastning 120 d: +0.0032
- Avkastning 5 d: +0.0026
- Rang avkastning 60 d: +0.0021
- Avstand til SMA200: +0.0020
- Tilbakekjøp 90 d: +0.0014
- Rang avkastning 20 d: +0.0013

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-04 (70 handelsdager, 60 med fasit = ca. 6.0 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.006 | -0.069 | 0.058 |
| Forum-oppmerksomhet mot normalt | 0.002 | -0.017 | 0.614 |
| Sentiment 5 d | 0.046 | -0.001 | 0.98 |
| Sentiment 20 d | 0.022 | 0.044 | 0.28 |
| Stemningen snur (5 d mot 20 d) | 0.048 | -0.006 | 0.854 |
| Forum positivt mens kursen faller | None | 0.021 | 0.486 |
| Andel nyhet/analyse-innlegg | 0.021 | -0.021 | 0.484 |
| Modellscore (uten forum) | -0.085 | -0.022 | 0.558 |
| Kombinert (modell + forum) | -0.183 | -0.01 | 0.766 |

Paper trading i perioden: modell alene -7.7 % (48 handler), modell + forum -10.0 % (48 handler), OSEBX +0.4 %. Tilfeldig median -0.7 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
