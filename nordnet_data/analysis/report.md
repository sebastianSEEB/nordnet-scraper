# Forum-sentiment mot avkastning

Generert 2026-12-03 17:31 UTC · 40,877 scorede innlegg · 4,791 aksje-dager · 117 aksjer · 2026-08-27 → 2026-12-02 (70 handelsdager) · marked: OSEBX

## Konklusjon

Sentimentet henger mye tettere sammen med samme dags kurs (0.121) enn neste dags (0.015) – forumet reagerer mest på bevegelser som allerede har skjedd. Neste-dags-sammenhengen (IC 0.017) er ikke statistisk skillbar fra flaks (p = 0.284). Ingen modell slår «gjett 0» på ukjente data ennå – det vanligste utfallet med lite data. Med 70 handelsdager er alt dette foreløpig; ca. 6–12 måneder data trengs før konklusjonene blir solide.

## 1. Reagerer forumet, eller forutsier det?

| Sammenheng | Korrelasjon (Spearman) | p-verdi | n |
|---|---|---|---|
| Sentiment ↔ meravkastning samme dag | 0.121 | 0.000 | 4,790 |
| Sentiment → meravkastning neste dag | 0.015 | 0.286 | 4,791 |
| Sentiment → meravkastning neste 5 dager* | 0.000 | 0.976 | 4,555 |

*5-dagers vinduer overlapper, så p-verdien der er for optimistisk.

![Sentiment-kvintiler](sentiment_quintiles.png)

## 2. Tverrsnitts-IC og tilfeldighetstest

Snitt daglig IC: **0.017** (t = 1.20, 70 dager, positiv 56 % av dagene).
Tilfeldighetstest (2000 stokkinger): p = **0.284**. Stokkede data gir |IC| over 0.030 i 5 % av tilfellene.

IC over 0,02–0,03 som holder seg over tid regnes som interessant i kvant-verdenen. p under 0,05 betyr at sammenhengen sjelden oppstår av ren flaks.

![IC over tid](ic_over_time.png)

## 3. Modeller – ut-av-utvalget (walk-forward)

| Modell | MAE | RMSE | R² mot «gjett 0» | Treff på retning | IC | Long–short per dag |
|---|---|---|---|---|---|---|
| Gjett 0 (nullmodell) | 1.74 % | 3.00 % | 0.0000 | – | – | – |
| Gjett snittet | 1.74 % | 3.00 % | -0.0009 | 49.9 % | – | – |
| Lineær: kun snitt-sentiment | 1.74 % | 3.00 % | -0.0011 | 49.7 % | 0.007 | 0.131 % |
| Ridge: alle features | 1.75 % | 3.02 % | -0.0136 | 49.6 % | -0.016 | -0.139 % |
| Gradient boosting (grunne trær) | 1.77 % | 3.05 % | -0.0354 | 50.5 % | 0.008 | -0.077 % |

R² over 0 betyr at modellen bommer mindre enn å bare gjette 0 % meravkastning. Med daglige aksjeavkastninger er selv 0,005 bra – de fleste ekte signaler er svake.

![Feil per uke](model_errors.png)

### Overtilpasning: treningsdata vs. ukjente data

| Modell | R² på treningsdata | R² ut-av-utvalget |
|---|---|---|
| Lineær: kun snitt-sentiment | 0.0000 | -0.0011 |
| Ridge: alle features | 0.0016 | -0.0136 |
| Gradient boosting (grunne trær) | 0.0872 | -0.0354 |

Stort gap = modellen har lært støy i treningsdataene som ikke gjentar seg.

## Kjente svakheter

- Scraperen ser bare de ~10 nyeste innleggene per aksje per kjøring, og GitHub hopper over noen timer. Travle dager er derfor underrepresentert.
- Tidspunkt er estimert fra «for N t siden» (presisjon ~1 time, «for N døgn siden» ~1 døgn). Vi bruker seneste mulige tidspunkt, så signaler kan komme en dag for sent, aldri for tidlig.
- Meravkastning = aksje minus indeks (ingen beta-justering). Aksjer med høy beta ser bedre ut i stigende marked.
- Kurser fra Yahoo Finance; noen småaksjer kan mangle eller ha hull.
- Ingen handelskostnader i long–short-tallet. Spread i småaksjer kan alene spise et svakt signal.
- Sentiment er scoret av en språkmodell – den kan feiltolke ironi og forum-slang.

_Dette er en analyse av historiske sammenhenger, ikke en kjøps- eller salgsanbefaling._
