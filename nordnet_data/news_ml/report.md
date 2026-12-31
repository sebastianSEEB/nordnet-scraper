# Nyhets-ML: paper trading-backtest

Generert 2026-12-31T22:11 UTC · 120 aksjer · 39690 børsmeldinger
Testperiode (modellen har aldri sett disse dagene): 2021-12-01 → 2026-12-30

| | ML-strategi | Regel (KOG-mønster) | OSEBX |
|---|---|---|---|
| Total avkastning | -18.5 % | +8.0 % | +84.1 % |
| Årlig (CAGR) | -4.0 % | +1.5 % | +12.8 % |
| Største fall | -44.0 % | -5.7 % | -16.1 % |
| Sharpe | -0.13 | 0.45 | 0.91 |
| Handler | 981 | 56 | – |
| Treffrate | +48.9 % | +55.4 % | – |

**Tilfeldighetstest:** 95.0 % av 300 tilfeldige porteføljer med samme handelsfrekvens endte like godt eller bedre (median tilfeldig: +27.5 %).

**AUC ut-av-utvalget:** 0.502 (0,50 = mynt­kast) · **IC:** 0.014 (t = 3.6)

## Viktigste signaler (permutasjon, siste 9 mnd)

- Kursreaksjon på forrige rapport: +0.0053
- Rang volatilitet: +0.0043
- Avkastning 120 d: +0.0035
- Rang avkastning 60 d: +0.0032
- Omsetning (log): +0.0029
- Kursreaksjon på kontrakter 90 d: +0.0029
- Avkastning 60 d: +0.0023
- Avkastning 5 d: +0.0019
- OSEBX volatilitet: +0.0019
- Tilbakekjøp 90 d: +0.0018

## ⚠ Sentiment-scoringen feiler

Siste forsøk 2026-10-30T12:59: HTTP 400: {"type":"error","error":{"type":"invalid_request_error","message":"Your credit balance is too low to access the Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."},"request_i

## Forumsentiment som tillegg

Periode med forumdata: 2026-08-31 → 2026-12-30 (86 handelsdager, 76 med fasit = ca. 7.6 uavhengige 10-dagersperioder).

| Signal | Samme dag (reagerer) | Neste 10 dager (forutsier) | p (tilfeldig) |
|---|---|---|---|
| Antall innlegg 5 d | 0.014 | -0.042 | 0.242 |
| Forum-oppmerksomhet mot normalt | 0.005 | -0.029 | 0.3 |
| Sentiment 5 d | 0.045 | 0.023 | 0.418 |
| Sentiment 20 d | 0.022 | 0.075 | 0.03 |
| Stemningen snur (5 d mot 20 d) | 0.045 | -0.005 | 0.796 |
| Forum positivt mens kursen faller | None | 0.036 | 0.174 |
| Andel nyhet/analyse-innlegg | 0.021 | -0.005 | 0.824 |
| Modellscore (uten forum) | -0.105 | -0.032 | 0.328 |
| Kombinert (modell + forum) | -0.196 | -0.009 | 0.772 |

Paper trading i perioden: modell alene +1.1 % (56 handler), modell + forum -6.9 % (64 handler), OSEBX +3.4 %. Tilfeldig median +4.2 %.

## Begrensninger

- Universet er dagens watchlist (overlevelsesskjevhet: aksjer som gikk konkurs er ikke med).
- Markedsverdi bakover i tid bruker dagens aksjeantall.
- Kontraktsverdier tolkes fra tekst med faste valutakurser - grovt.
- Kvartalsrapport-dato er estimert (~63 handelsdager etter forrige).
- Dette er forskning, ikke investeringsråd.
