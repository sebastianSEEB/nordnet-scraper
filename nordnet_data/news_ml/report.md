# Nyhets-ML: paper trading-backtest

Generert 2026-12-18T20:51 UTC · 120 aksjer · 39579 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-18

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +4.7 % | +35.6 % | +76.8 % |
| Årlig (CAGR) | +0.9 % | +6.2 % | +12.0 % |
| Største fall | -36.6 % | -5.8 % | -16.1 % |
| Sharpe | 0.14 | 1.00 | 0.86 |
| Handler | 992 | 59 | – |
| Treffrate | +48.2 % | +55.9 % | – |

**Tilfeldighetstest:** 69.7 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +22.5 %).

**AUC ut-av-utvalget:** 0.501 (0,50 = mynt­kast) · **IC:** 0.016 (t = 4.1)

## Viktigste signaler (permutasjon, siste 9 mnd)

- OSEBX volatilitet: +0.0054
- Avkastning 120 d: +0.0047
- Rang avkastning 60 d: +0.0040
- Omsetning (log): +0.0036
- Rang volatilitet: +0.0025
- Kursreaksjon på kontrakter 90 d: +0.0019
- Avkastning 5 d: +0.0017
- Avkastning 60 d: +0.0017
- Antall meldinger 30 d: +0.0016
- Rang avkastning 20 d: +0.0016

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-18 (80 handelsdager, 70 med fasit = ca. 7.0 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.004 | -0.055 | 0.108 |
| Forum-oppmerksomhet mot normalt | -0.002 | -0.028 | 0.338 |
| Sentiment 5 d | 0.05 | 0.015 | 0.63 |
| Sentiment 20 d | 0.027 | 0.063 | 0.096 |
| Stemningen snur (5 d mot 20 d) | 0.044 | -0.002 | 0.966 |
| Forum positivt mens kursen faller | None | 0.025 | 0.4 |
| Andel nyhet/analyse-innlegg | 0.018 | -0.016 | 0.582 |
| Modellscore (uten forum) | -0.088 | -0.021 | 0.53 |
| Kombinert (modell + forum) | -0.182 | -0.007 | 0.82 |

Paper trading i perioden: modell alene -8.2 % (56 handler), modell + forum -8.8 % (56 handler), OSEBX -0.7 %. Tilfeldig median -0.1 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
