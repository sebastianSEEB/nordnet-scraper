# Nyhets-ML: paper trading-backtest

Generert 2026-12-10T06:31 UTC · 120 aksjer · 39365 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-08

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +13.8 % | +35.6 % | +79.9 % |
| Årlig (CAGR) | +2.6 % | +6.2 % | +12.4 % |
| Største fall | -41.7 % | -5.8 % | -16.1 % |
| Sharpe | 0.23 | 1.01 | 0.89 |
| Handler | 983 | 59 | – |
| Treffrate | +49.2 % | +55.9 % | – |

**Tilfeldighetstest:** 66.3 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +26.4 %).

**AUC ut-av-utvalget:** 0.499 (0,50 = mynt­kast) · **IC:** 0.013 (t = 3.5)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Kursreaksjon på forrige rapport: +0.0063
- Omsetning (log): +0.0061
- OSEBX volatilitet: +0.0051
- Kursreaksjon på kontrakter 90 d: +0.0040
- Rang volatilitet: +0.0036
- Rang avkastning 60 d: +0.0033
- Guiding/oppdatering 30 d: +0.0027
- Avkastning 120 d: +0.0026
- Avkastning 5 d: +0.0025
- Tilbakekjøp 90 d: +0.0019

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-08 (72 handelsdager, 62 med fasit = ca. 6.2 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.002 | -0.061 | 0.096 |
| Forum-oppmerksomhet mot normalt | -0.001 | -0.013 | 0.718 |
| Sentiment 5 d | 0.05 | -0.003 | 0.91 |
| Sentiment 20 d | 0.024 | 0.047 | 0.248 |
| Stemningen snur (5 d mot 20 d) | 0.05 | -0.009 | 0.78 |
| Forum positivt mens kursen faller | None | 0.017 | 0.564 |
| Andel nyhet/analyse-innlegg | 0.017 | -0.02 | 0.484 |
| Modellscore (uten forum) | -0.088 | -0.034 | 0.352 |
| Kombinert (modell + forum) | -0.183 | -0.02 | 0.536 |

Paper trading i perioden: modell alene -12.5 % (49 handler), modell + forum -5.9 % (54 handler), OSEBX +1.0 %. Tilfeldig median +0.1 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
