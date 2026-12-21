# Nyhets-ML: paper trading-backtest

Generert 2026-12-21T23:20 UTC · 120 aksjer · 39579 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-18

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +65.0 % | +35.6 % | +76.8 % |
| Årlig (CAGR) | +10.4 % | +6.2 % | +12.0 % |
| Største fall | -33.5 % | -5.8 % | -16.1 % |
| Sharpe | 0.63 | 1.00 | 0.86 |
| Handler | 991 | 59 | – |
| Treffrate | +51.6 % | +55.9 % | – |

**Tilfeldighetstest:** 11.3 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +18.7 %).

**AUC ut-av-utvalget:** 0.499 (0,50 = mynt­kast) · **IC:** 0.014 (t = 3.6)

## Viktigste signaler (permutasjon, siste 9 mnd)

- OSEBX volatilitet: +0.0063
- Rang avkastning 60 d: +0.0049
- Omsetning (log): +0.0032
- Avkastning 120 d: +0.0032
- Avkastning 60 d: +0.0022
- Rang volatilitet: +0.0019
- Avkastning 5 d: +0.0017
- Tilbakekjøp 90 d: +0.0015
- Volum-z (20 d mot 60 d): +0.0015
- Kontraktsverdi siden rapport / markedsverdi: +0.0012

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-18 (80 handelsdager, 70 med fasit = ca. 7.0 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.004 | -0.055 | 0.106 |
| Forum-oppmerksomhet mot normalt | -0.002 | -0.028 | 0.324 |
| Sentiment 5 d | 0.05 | 0.016 | 0.628 |
| Sentiment 20 d | 0.026 | 0.063 | 0.094 |
| Stemningen snur (5 d mot 20 d) | 0.046 | -0.001 | 0.966 |
| Forum positivt mens kursen faller | None | 0.025 | 0.386 |
| Andel nyhet/analyse-innlegg | 0.018 | -0.016 | 0.584 |
| Modellscore (uten forum) | -0.092 | -0.018 | 0.574 |
| Kombinert (modell + forum) | -0.184 | -0.005 | 0.882 |

Paper trading i perioden: modell alene -5.6 % (56 handler), modell + forum -6.7 % (56 handler), OSEBX -0.7 %. Tilfeldig median +0.0 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
