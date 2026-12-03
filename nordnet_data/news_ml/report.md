# Nyhets-ML: paper trading-backtest

Generert 2026-12-03T18:30 UTC · 119 aksjer · 39311 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-03

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +5.6 % | +35.6 % | +78.7 % |
| Årlig (CAGR) | +1.1 % | +6.3 % | +12.3 % |
| Største fall | -43.5 % | -5.8 % | -16.1 % |
| Sharpe | 0.15 | 1.01 | 0.88 |
| Handler | 978 | 59 | – |
| Treffrate | +49.3 % | +55.9 % | – |

**Tilfeldighetstest:** 70.7 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +25.2 %).

**AUC ut-av-utvalget:** 0.500 (0,50 = mynt­kast) · **IC:** 0.015 (t = 4.1)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Omsetning (log): +0.0050
- Avkastning 120 d: +0.0047
- Rang volatilitet: +0.0041
- Kursreaksjon på forrige rapport: +0.0026
- Avkastning 5 d: +0.0022
- Kursreaksjon på kontrakter 90 d: +0.0017
- OSEBX volatilitet: +0.0016
- Emisjoner/lån 90 d: +0.0015
- Rang avkastning 60 d: +0.0012
- Avstand til SMA200: +0.0011

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-03 (69 handelsdager, 59 med fasit = ca. 5.9 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.011 | -0.07 | 0.062 |
| Forum-oppmerksomhet mot normalt | 0.003 | -0.018 | 0.578 |
| Sentiment 5 d | 0.046 | -0.001 | 0.99 |
| Sentiment 20 d | 0.021 | 0.043 | 0.244 |
| Stemningen snur (5 d mot 20 d) | 0.048 | -0.005 | 0.84 |
| Forum positivt mens kursen faller | None | 0.022 | 0.434 |
| Andel nyhet/analyse-innlegg | 0.023 | -0.02 | 0.5 |
| Modellscore (uten forum) | -0.111 | -0.015 | 0.716 |
| Kombinert (modell + forum) | -0.202 | -0.004 | 0.874 |

Paper trading i perioden: modell alene -4.8 % (46 handler), modell + forum +16.2 % (48 handler), OSEBX +0.3 %. Tilfeldig median -0.3 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
