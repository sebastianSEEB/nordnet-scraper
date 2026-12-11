# Nyhets-ML: paper trading-backtest

Generert 2026-12-11T08:18 UTC · 120 aksjer · 39389 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-09

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +35.4 % | +35.6 % | +80.9 % |
| Årlig (CAGR) | +6.2 % | +6.2 % | +12.5 % |
| Største fall | -43.9 % | -5.8 % | -16.1 % |
| Sharpe | 0.42 | 1.01 | 0.90 |
| Handler | 981 | 59 | – |
| Treffrate | +50.2 % | +55.9 % | – |

**Tilfeldighetstest:** 40.3 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +30.3 %).

**AUC ut-av-utvalget:** 0.500 (0,50 = mynt­kast) · **IC:** 0.016 (t = 4.2)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Kursreaksjon på forrige rapport: +0.0046
- Avkastning 120 d: +0.0036
- Omsetning (log): +0.0035
- OSEBX volatilitet: +0.0029
- Rang volatilitet: +0.0028
- Rang avkastning 60 d: +0.0023
- Tilbakekjøp 90 d: +0.0016
- Avkastning 60 d: +0.0015
- Avkastning 5 d: +0.0015
- RSI 14: +0.0013

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-09 (73 handelsdager, 63 med fasit = ca. 6.3 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.006 | -0.057 | 0.12 |
| Forum-oppmerksomhet mot normalt | -0.0 | -0.011 | 0.722 |
| Sentiment 5 d | 0.049 | -0.002 | 0.944 |
| Sentiment 20 d | 0.024 | 0.049 | 0.24 |
| Stemningen snur (5 d mot 20 d) | 0.047 | -0.01 | 0.768 |
| Forum positivt mens kursen faller | None | 0.018 | 0.534 |
| Andel nyhet/analyse-innlegg | 0.018 | -0.018 | 0.534 |
| Modellscore (uten forum) | -0.09 | -0.006 | 0.86 |
| Kombinert (modell + forum) | -0.184 | 0.003 | 0.916 |

Paper trading i perioden: modell alene -4.7 % (49 handler), modell + forum -6.9 % (56 handler), OSEBX +1.6 %. Tilfeldig median +1.8 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
