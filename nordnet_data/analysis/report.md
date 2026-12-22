# Forum-sentiment mot avkastning

Generert 2026-12-22 21:03 UTC · 47,794 scorede innlegg · 5,530 aksje-dager · 115 aksjer · 2026-08-27 → 2026-12-21 (83 handelsdager) · marked: OSEBX

## Konklusjon

Sentimentet henger mye tettere sammen med samme dags kurs (0.110) enn neste dags (0.015) – forumet reagerer mest på bevegelser som allerede har skjedd. Neste-dags-sammenhengen (IC 0.016) er ikke statistisk skillbar fra flaks (p = 0.247). Ingen modell slår «gjett 0» på ukjente data ennå – det vanligste utfallet med lite data. Med 83 handelsdager er alt dette foreløpig; ca. 6–12 måneder data trengs før konklusjonene blir solide.

## 1. Reagerer forumet, eller forutsier det?

| Sammenheng | Korrelasjon (Spearman) | p-verdi | n |
|---|---|---|---|
| Sentiment ↔ meravkastning samme dag | 0.110 | 0.000 | 5,526 |
| Sentiment → meravkastning neste dag | 0.015 | 0.255 | 5,530 |
| Sentiment → meravkastning neste 5 dager* | 0.008 | 0.568 | 5,260 |

*5-dagers vinduer overlapper, så p-verdien der er for optimistisk.

![Sentiment-kvintiler](sentiment_quintiles.png)

## 2. Tverrsnitts-IC og tilfeldighetstest

Snitt daglig IC: **0.016** (t = 1.26, 83 dager, positiv 57 % av dagene).
Tilfeldighetstest (2000 stokkinger): p = **0.247**. Stokkede data gir |IC| over 0.026 i 5 % av tilfellene.

IC over 0,02–0,03 som holder seg over tid regnes som interessant i kvant-verdenen. p under 0,05 betyr at sammenhengen sjelden oppstår av ren flaks.

![IC over tid](ic_over_time.png)

## 3. Modeller – ut-av-utvalget (walk-forward)

| Modell | MAE | RMSE | R² mot «gjett 0» | Treff på retning | IC | Long–short per dag |
|---|---|---|---|---|---|---|
| Gjett 0 (nullmodell) | 1.72 % | 3.02 % | 0.0000 | – | – | – |
| Gjett snittet | 1.72 % | 3.02 % | -0.0007 | 49.9 % | – | – |
| Lineær: kun snitt-sentiment | 1.72 % | 3.02 % | -0.0010 | 49.8 % | -0.016 | -0.079 % |
| Ridge: alle features | 1.73 % | 3.03 % | -0.0125 | 49.4 % | -0.017 | -0.223 % |
| Gradient boosting (grunne trær) | 1.75 % | 3.06 % | -0.0298 | 49.4 % | -0.004 | -0.133 % |

R² over 0 betyr at modellen bommer mindre enn å bare gjette 0 % meravkastning. Med daglige aksjeavkastninger er selv 0,005 bra – de fleste ekte signaler er svake.

![Feil per uke](model_errors.png)

### Overtilpasning: treningsdata vs. ukjente data

| Modell | R² på treningsdata | R² ut-av-utvalget |
|---|---|---|
| Lineær: kun snitt-sentiment | 0.0001 | -0.0010 |
| Ridge: alle features | 0.0010 | -0.0125 |
| Gradient boosting (grunne trær) | 0.0782 | -0.0298 |

Stort gap = modellen har lært støy i treningsdataene som ikke gjentar seg.

## Kjente svakheter

- Scraperen ser bare de ~10 nyeste innleggene per aksje per kjøring, og GitHub hopper over noen timer. Travle dager er derfor underrepresentert.
- Tidspunkt er estimert fra «for N t siden» (presisjon ~1 time, «for N døgn siden» ~1 døgn). Vi bruker seneste mulige tidspunkt, så signaler kan komme en dag for sent, aldri for tidlig.
- Meravkastning = aksje minus indeks (ingen beta-justering). Aksjer med høy beta ser bedre ut i stigende marked.
- Kurser fra Yahoo Finance; noen småaksjer kan mangle eller ha hull.
- Ingen handelskostnader i long–short-tallet. Spread i småaksjer kan alene spise et svakt signal.
- Sentiment er scoret av en språkmodell – den kan feiltolke ironi og forum-slang.

_Dette er en analyse av historiske sammenhenger, ikke en kjøps- eller salgsanbefaling._
