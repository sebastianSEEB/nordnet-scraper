# Nyhets-ML: paper trading-backtest

Generert 2026-12-16T07:54 UTC · 120 aksjer · 39473 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-14

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +44.3 % | +35.6 % | +75.8 % |
| Årlig (CAGR) | +7.6 % | +6.2 % | +11.9 % |
| Største fall | -24.9 % | -5.8 % | -16.1 % |
| Sharpe | 0.48 | 1.01 | 0.85 |
| Handler | 986 | 59 | – |
| Treffrate | +51.8 % | +55.9 % | – |

**Tilfeldighetstest:** 23.3 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +21.2 %).

**AUC ut-av-utvalget:** 0.501 (0,50 = mynt­kast) · **IC:** 0.018 (t = 4.8)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Rang volatilitet: +0.0043
- Kursreaksjon på forrige rapport: +0.0039
- Omsetning (log): +0.0039
- Rang avkastning 60 d: +0.0029
- OSEBX volatilitet: +0.0029
- Kursreaksjon på kontrakter 90 d: +0.0026
- Tilbakekjøp 90 d: +0.0022
- Avkastning 5 d: +0.0022
- Avkastning 120 d: +0.0016
- Volum-z (20 d mot 60 d): +0.0014

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-14 (76 handelsdager, 66 med fasit = ca. 6.6 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.004 | -0.054 | 0.13 |
| Forum-oppmerksomhet mot normalt | -0.001 | -0.018 | 0.564 |
| Sentiment 5 d | 0.051 | 0.005 | 0.894 |
| Sentiment 20 d | 0.024 | 0.056 | 0.172 |
| Stemningen snur (5 d mot 20 d) | 0.049 | -0.007 | 0.836 |
| Forum positivt mens kursen faller | None | 0.024 | 0.418 |
| Andel nyhet/analyse-innlegg | 0.016 | -0.013 | 0.662 |
| Modellscore (uten forum) | -0.092 | -0.025 | 0.48 |
| Kombinert (modell + forum) | -0.187 | -0.008 | 0.79 |

Paper trading i perioden: modell alene -12.8 % (53 handler), modell + forum -11.6 % (56 handler), OSEBX -1.3 %. Tilfeldig median -1.6 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
