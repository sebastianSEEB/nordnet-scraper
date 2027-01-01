# Nyhets-ML: paper trading-backtest

Generert 2027-01-01T22:29 UTC · 120 aksjer · 39690 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-30

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +23.0 % | +8.0 % | +84.1 % |
| Årlig (CAGR) | +4.2 % | +1.5 % | +12.8 % |
| Største fall | -37.0 % | -5.7 % | -16.1 % |
| Sharpe | 0.32 | 0.45 | 0.91 |
| Handler | 989 | 56 | – |
| Treffrate | +48.6 % | +55.4 % | – |

**Tilfeldighetstest:** 62.7 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +31.0 %).

**AUC ut-av-utvalget:** 0.501 (0,50 = mynt­kast) · **IC:** 0.015 (t = 3.9)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Rang volatilitet: +0.0055
- Omsetning (log): +0.0043
- Kursreaksjon på forrige rapport: +0.0040
- OSEBX volatilitet: +0.0039
- Rang avkastning 60 d: +0.0026
- Kursreaksjon på kontrakter 90 d: +0.0023
- Avkastning 5 d: +0.0020
- Avkastning 60 d: +0.0019
- Avkastning 120 d: +0.0018
- Tilbakekjøp 90 d: +0.0015

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-30 (86 handelsdager, 76 med fasit = ca. 7.6 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.014 | -0.042 | 0.242 |
| Forum-oppmerksomhet mot normalt | 0.006 | -0.027 | 0.344 |
| Sentiment 5 d | 0.043 | 0.021 | 0.462 |
| Sentiment 20 d | 0.022 | 0.073 | 0.032 |
| Stemningen snur (5 d mot 20 d) | 0.044 | -0.009 | 0.69 |
| Forum positivt mens kursen faller | None | 0.035 | 0.168 |
| Andel nyhet/analyse-innlegg | 0.02 | -0.005 | 0.834 |
| Modellscore (uten forum) | -0.103 | -0.042 | 0.23 |
| Kombinert (modell + forum) | -0.197 | -0.015 | 0.6 |

Paper trading i perioden: modell alene -0.3 % (58 handler), modell + forum +4.1 % (64 handler), OSEBX +3.4 %. Tilfeldig median +4.2 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
