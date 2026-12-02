# Nyhets-ML: paper trading-backtest

Generert 2026-12-02T14:09 UTC · 120 aksjer · 39289 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-02

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +40.6 % | +35.6 % | +79.1 % |
| Årlig (CAGR) | +7.0 % | +6.3 % | +12.4 % |
| Største fall | -30.6 % | -5.8 % | -16.1 % |
| Sharpe | 0.47 | 1.01 | 0.89 |
| Handler | 984 | 59 | – |
| Treffrate | +49.4 % | +55.9 % | – |

**Tilfeldighetstest:** 26.0 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +16.0 %).

**AUC ut-av-utvalget:** 0.501 (0,50 = mynt­kast) · **IC:** 0.018 (t = 4.7)

## Viktigste signaler (permutasjon, siste 9 mnd)

- OSEBX volatilitet: +0.0060
- Omsetning (log): +0.0059
- Kursreaksjon på forrige rapport: +0.0055
- Kursreaksjon på kontrakter 90 d: +0.0034
- Rang volatilitet: +0.0034
- Rang avkastning 60 d: +0.0030
- Avkastning 120 d: +0.0030
- Rang avkastning 20 d: +0.0018
- Avkastning 5 d: +0.0017
- Kontraktsverdi 90 d / markedsverdi: +0.0015

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-02 (68 handelsdager, 58 med fasit = ca. 5.8 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.009 | -0.074 | 0.066 |
| Forum-oppmerksomhet mot normalt | 0.002 | -0.017 | 0.566 |
| Sentiment 5 d | 0.044 | -0.001 | 0.988 |
| Sentiment 20 d | 0.019 | 0.042 | 0.258 |
| Stemningen snur (5 d mot 20 d) | 0.049 | -0.005 | 0.88 |
| Forum positivt mens kursen faller | None | 0.024 | 0.468 |
| Andel nyhet/analyse-innlegg | 0.022 | -0.019 | 0.522 |
| Modellscore (uten forum) | -0.092 | -0.011 | 0.754 |
| Kombinert (modell + forum) | -0.19 | 0.001 | 0.988 |

Paper trading i perioden: modell alene -8.9 % (46 handler), modell + forum -9.1 % (48 handler), OSEBX +0.6 %. Tilfeldig median -1.6 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
