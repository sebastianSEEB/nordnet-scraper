# Nyhets-ML: paper trading-backtest

Generert 2026-12-30T22:26 UTC · 120 aksjer · 39690 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-30

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | +8.2 % | +8.0 % | +84.1 % |
| Årlig (CAGR) | +1.6 % | +1.5 % | +12.8 % |
| Største fall | -49.7 % | -5.7 % | -16.1 % |
| Sharpe | 0.18 | 0.45 | 0.91 |
| Handler | 990 | 56 | – |
| Treffrate | +48.4 % | +55.4 % | – |

**Tilfeldighetstest:** 70.3 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +22.7 %).

**AUC ut-av-utvalget:** 0.501 (0,50 = mynt­kast) · **IC:** 0.014 (t = 3.6)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Rang volatilitet: +0.0065
- Kursreaksjon på forrige rapport: +0.0062
- Avkastning 120 d: +0.0044
- Kursreaksjon på kontrakter 90 d: +0.0042
- OSEBX volatilitet: +0.0038
- Rang avkastning 60 d: +0.0037
- Omsetning (log): +0.0034
- Tilbakekjøp 90 d: +0.0018
- OSEBX 20 d: +0.0015
- Avkastning 5 d: +0.0015

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-30 (86 handelsdager, 76 med fasit = ca. 7.6 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.014 | -0.042 | 0.242 |
| Forum-oppmerksomhet mot normalt | 0.005 | -0.029 | 0.3 |
| Sentiment 5 d | 0.045 | 0.023 | 0.418 |
| Sentiment 20 d | 0.022 | 0.075 | 0.028 |
| Stemningen snur (5 d mot 20 d) | 0.046 | -0.005 | 0.796 |
| Forum positivt mens kursen faller | None | 0.036 | 0.174 |
| Andel nyhet/analyse-innlegg | 0.021 | -0.005 | 0.826 |
| Modellscore (uten forum) | -0.103 | -0.034 | 0.302 |
| Kombinert (modell + forum) | -0.196 | -0.011 | 0.686 |

Paper trading i perioden: modell alene +1.0 % (57 handler), modell + forum +2.9 % (64 handler), OSEBX +3.4 %. Tilfeldig median +4.2 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
