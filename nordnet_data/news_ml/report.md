# Nyhets-ML: paper trading-backtest

Generert 2026-12-22T21:46 UTC · 119 aksjer · 39634 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-22

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +42.8 % | +35.6 % | +80.3 % |
| Årlig (CAGR) | +7.3 % | +6.2 % | +12.4 % |
| Største fall | -31.8 % | -5.8 % | -16.1 % |
| Sharpe | 0.48 | 1.01 | 0.89 |
| Handler | 990 | 56 | – |
| Treffrate | +51.0 % | +57.1 % | – |

**Tilfeldighetstest:** 28.3 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +22.2 %).

**AUC ut-av-utvalget:** 0.501 (0,50 = mynt­kast) · **IC:** 0.017 (t = 4.4)

## Viktigste signaler (permutasjon, siste 9 mnd)

- OSEBX volatilitet: +0.0066
- Omsetning (log): +0.0044
- Kursreaksjon på kontrakter 90 d: +0.0041
- Avkastning 120 d: +0.0039
- Rang avkastning 60 d: +0.0038
- Volum-z (20 d mot 60 d): +0.0023
- Dager siden kvartalsrapport: +0.0023
- Avkastning 60 d: +0.0021
- Oppkjøp/fusjon 90 d: +0.0020
- Kursreaksjon på forrige rapport: +0.0018

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-22 (82 handelsdager, 72 med fasit = ca. 7.2 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.005 | -0.055 | 0.1 |
| Forum-oppmerksomhet mot normalt | -0.003 | -0.034 | 0.25 |
| Sentiment 5 d | 0.047 | 0.011 | 0.72 |
| Sentiment 20 d | 0.024 | 0.062 | 0.078 |
| Stemningen snur (5 d mot 20 d) | 0.045 | -0.003 | 0.922 |
| Forum positivt mens kursen faller | None | 0.027 | 0.348 |
| Andel nyhet/analyse-innlegg | 0.022 | -0.016 | 0.588 |
| Modellscore (uten forum) | -0.095 | -0.03 | 0.37 |
| Kombinert (modell + forum) | -0.187 | -0.013 | 0.606 |

Paper trading i perioden: modell alene -2.2 % (58 handler), modell + forum -1.4 % (62 handler), OSEBX +1.3 %. Tilfeldig median +0.4 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
