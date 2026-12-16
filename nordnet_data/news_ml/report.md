# Nyhets-ML: paper trading-backtest

Generert 2026-12-16T23:16 UTC · 120 aksjer · 39499 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-15

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | -19.5 % | +35.6 % | +73.7 % |
| Årlig (CAGR) | -4.2 % | +6.2 % | +11.6 % |
| Største fall | -45.7 % | -5.8 % | -16.1 % |
| Sharpe | -0.15 | 1.00 | 0.84 |
| Handler | 986 | 59 | – |
| Treffrate | +49.8 % | +55.9 % | – |

**Tilfeldighetstest:** 93.3 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +15.3 %).

**AUC ut-av-utvalget:** 0.501 (0,50 = mynt­kast) · **IC:** 0.017 (t = 4.5)

## Viktigste signaler (permutasjon, siste 9 mnd)

- OSEBX volatilitet: +0.0051
- Omsetning (log): +0.0040
- Avkastning 120 d: +0.0038
- Rang avkastning 60 d: +0.0035
- Kursreaksjon på forrige rapport: +0.0027
- Rang volatilitet: +0.0025
- Tilbakekjøp 90 d: +0.0020
- Avkastning 5 d: +0.0015
- Kursreaksjon på kontrakter 90 d: +0.0015
- Kontraktsverdi siden rapport / markedsverdi: +0.0011

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-15 (77 handelsdager, 67 med fasit = ca. 6.7 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.005 | -0.054 | 0.124 |
| Forum-oppmerksomhet mot normalt | -0.002 | -0.022 | 0.462 |
| Sentiment 5 d | 0.049 | 0.008 | 0.804 |
| Sentiment 20 d | 0.024 | 0.058 | 0.16 |
| Stemningen snur (5 d mot 20 d) | 0.046 | -0.005 | 0.888 |
| Forum positivt mens kursen faller | None | 0.027 | 0.374 |
| Andel nyhet/analyse-innlegg | 0.017 | -0.016 | 0.578 |
| Modellscore (uten forum) | -0.096 | -0.017 | 0.622 |
| Kombinert (modell + forum) | -0.192 | -0.001 | 0.968 |

Paper trading i perioden: modell alene -6.0 % (54 handler), modell + forum -9.2 % (56 handler), OSEBX -2.4 %. Tilfeldig median -1.9 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
