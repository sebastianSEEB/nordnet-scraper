# Nyhets-ML: paper trading-backtest

Generert 2026-12-23T21:32 UTC · 120 aksjer · 39652 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-23

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +29.4 % | +35.6 % | +81.1 % |
| Årlig (CAGR) | +5.2 % | +6.2 % | +12.5 % |
| Største fall | -35.7 % | -5.8 % | -16.1 % |
| Sharpe | 0.38 | 1.00 | 0.89 |
| Handler | 997 | 59 | – |
| Treffrate | +49.9 % | +55.9 % | – |

**Tilfeldighetstest:** 42.0 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +22.7 %).

**AUC ut-av-utvalget:** 0.500 (0,50 = mynt­kast) · **IC:** 0.014 (t = 3.8)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Avkastning 120 d: +0.0042
- OSEBX volatilitet: +0.0033
- Kursreaksjon på forrige rapport: +0.0031
- Omsetning (log): +0.0028
- Rang volatilitet: +0.0020
- Kursreaksjon på kontrakter 90 d: +0.0017
- Kontraktsmeldinger 90 d: +0.0016
- Avkastning 5 d: +0.0014
- Rang avkastning 20 d: +0.0013
- Rang avkastning 60 d: +0.0010

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-23 (83 handelsdager, 73 med fasit = ca. 7.3 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.007 | -0.048 | 0.166 |
| Forum-oppmerksomhet mot normalt | -0.004 | -0.033 | 0.238 |
| Sentiment 5 d | 0.05 | 0.018 | 0.576 |
| Sentiment 20 d | 0.024 | 0.065 | 0.082 |
| Stemningen snur (5 d mot 20 d) | 0.048 | 0.0 | 0.982 |
| Forum positivt mens kursen faller | None | 0.03 | 0.296 |
| Andel nyhet/analyse-innlegg | 0.018 | -0.016 | 0.574 |
| Modellscore (uten forum) | -0.091 | -0.036 | 0.27 |
| Kombinert (modell + forum) | -0.183 | -0.018 | 0.544 |

Paper trading i perioden: modell alene -5.4 % (60 handler), modell + forum -3.3 % (64 handler), OSEBX +1.7 %. Tilfeldig median +1.5 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
