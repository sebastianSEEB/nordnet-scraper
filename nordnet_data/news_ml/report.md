# Nyhets-ML: paper trading-backtest

Generert 2026-12-01T07:15 UTC · 120 aksjer · 39220 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-11-27

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +25.4 % | +35.6 % | +74.3 % |
| Årlig (CAGR) | +4.6 % | +6.3 % | +11.8 % |
| Største fall | -31.5 % | -5.8 % | -16.1 % |
| Sharpe | 0.34 | 1.01 | 0.85 |
| Handler | 978 | 59 | – |
| Treffrate | +49.7 % | +55.9 % | – |

**Tilfeldighetstest:** 37.7 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +16.4 %).

**AUC ut-av-utvalget:** 0.500 (0,50 = mynt­kast) · **IC:** 0.016 (t = 4.1)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Omsetning (log): +0.0051
- OSEBX volatilitet: +0.0032
- Kursreaksjon på forrige rapport: +0.0030
- Avkastning 120 d: +0.0024
- Rang avkastning 60 d: +0.0020
- Avkastning 5 d: +0.0019
- Rang volatilitet: +0.0018
- Dager siden kvartalsrapport: +0.0018
- Avkastning 60 d: +0.0014
- Rang avkastning 20 d: +0.0013

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-11-27 (65 handelsdager, 55 med fasit = ca. 5.5 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.005 | -0.073 | 0.064 |
| Forum-oppmerksomhet mot normalt | 0.004 | -0.018 | 0.562 |
| Sentiment 5 d | 0.043 | -0.009 | 0.816 |
| Sentiment 20 d | 0.02 | 0.039 | 0.296 |
| Stemningen snur (5 d mot 20 d) | 0.046 | -0.012 | 0.68 |
| Forum positivt mens kursen faller | None | 0.021 | 0.526 |
| Andel nyhet/analyse-innlegg | 0.022 | -0.016 | 0.584 |
| Modellscore (uten forum) | -0.091 | -0.005 | 0.886 |
| Kombinert (modell + forum) | -0.191 | 0.003 | 0.926 |

Paper trading i perioden: modell alene -7.1 % (45 handler), modell + forum -8.5 % (48 handler), OSEBX -2.1 %. Tilfeldig median -4.0 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
