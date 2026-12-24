# Nyhets-ML: paper trading-backtest

Generert 2026-12-24T21:28 UTC · 120 aksjer · 39652 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-23

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +37.8 % | +8.0 % | +81.1 % |
| Årlig (CAGR) | +6.5 % | +1.5 % | +12.5 % |
| Største fall | -33.2 % | -5.7 % | -16.1 % |
| Sharpe | 0.45 | 0.45 | 0.89 |
| Handler | 981 | 56 | – |
| Treffrate | +49.8 % | +55.4 % | – |

**Tilfeldighetstest:** 30.7 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +22.0 %).

**AUC ut-av-utvalget:** 0.500 (0,50 = mynt­kast) · **IC:** 0.012 (t = 3.2)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Kursreaksjon på forrige rapport: +0.0048
- OSEBX volatilitet: +0.0045
- Kursreaksjon på kontrakter 90 d: +0.0034
- Omsetning (log): +0.0031
- Rang volatilitet: +0.0027
- Rang avkastning 60 d: +0.0022
- Avkastning 120 d: +0.0017
- Avkastning 5 d: +0.0016
- Guiding/oppdatering 30 d: +0.0016
- Avkastning 60 d: +0.0014

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-23 (83 handelsdager, 73 med fasit = ca. 7.3 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.009 | -0.051 | 0.176 |
| Forum-oppmerksomhet mot normalt | -0.002 | -0.028 | 0.314 |
| Sentiment 5 d | 0.05 | 0.025 | 0.406 |
| Sentiment 20 d | 0.025 | 0.075 | 0.032 |
| Stemningen snur (5 d mot 20 d) | 0.047 | -0.001 | 0.986 |
| Forum positivt mens kursen faller | None | 0.032 | 0.244 |
| Andel nyhet/analyse-innlegg | 0.02 | -0.014 | 0.582 |
| Modellscore (uten forum) | -0.103 | -0.035 | 0.28 |
| Kombinert (modell + forum) | -0.192 | -0.012 | 0.676 |

Paper trading i perioden: modell alene +4.1 % (58 handler), modell + forum -8.0 % (64 handler), OSEBX +1.7 %. Tilfeldig median +1.1 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
