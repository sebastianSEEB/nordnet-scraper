# Forum-sentiment mot avkastning

Generert 2026-12-17 19:58 UTC · 45,830 scorede innlegg · 5,314 aksje-dager · 115 aksjer · 2026-08-27 → 2026-12-16 (80 handelsdager) · marked: OSEBX

## Konklusjon

Sentimentet henger mye tettere sammen med samme dags kurs (0.115) enn neste dags (0.018) – forumet reagerer mest på bevegelser som allerede har skjedd. Neste-dags-sammenhengen (IC 0.020) er ikke statistisk skillbar fra flaks (p = 0.157). Ingen modell slår «gjett 0» på ukjente data ennå – det vanligste utfallet med lite data. Med 80 handelsdager er alt dette foreløpig; ca. 6–12 måneder data trengs før konklusjonene blir solide.

## 1. Reagerer forumet, eller forutsier det?

| Sammenheng | Korrelasjon (Spearman) | p-verdi | n |
|---|---|---|---|
| Sentiment ↔ meravkastning samme dag | 0.115 | 0.000 | 5,310 |
| Sentiment → meravkastning neste dag | 0.018 | 0.195 | 5,314 |
| Sentiment → meravkastning neste 5 dager* | 0.007 | 0.593 | 5,080 |

*5-dagers vinduer overlapper, så p-verdien der er for optimistisk.

![Sentiment-kvintiler](sentiment_quintiles.png)

## 2. Tverrsnitts-IC og tilfeldighetstest

Snitt daglig IC: **0.020** (t = 1.57, 80 dager, positiv 57 % av dagene).
Tilfeldighetstest (2000 stokkinger): p = **0.157**. Stokkede data gir |IC| over 0.028 i 5 % av tilfellene.

IC over 0,02–0,03 som holder seg over tid regnes som interessant i kvant-verdenen. p under 0,05 betyr at sammenhengen sjelden oppstår av ren flaks.

![IC over tid](ic_over_time.png)

## 3. Modeller – ut-av-utvalget (walk-forward)

| Modell | MAE | RMSE | R² mot «gjett 0» | Treff på retning | IC | Long–short per dag |
|---|---|---|---|---|---|---|
| Gjett 0 (nullmodell) | 1.73 % | 2.98 % | 0.0000 | – | – | – |
| Gjett snittet | 1.73 % | 2.98 % | -0.0008 | 50.2 % | – | – |
| Lineær: kun snitt-sentiment | 1.73 % | 2.98 % | -0.0010 | 50.1 % | -0.013 | -0.064 % |
| Ridge: alle features | 1.74 % | 3.00 % | -0.0135 | 49.1 % | -0.020 | -0.262 % |
| Gradient boosting (grunne trær) | 1.76 % | 3.02 % | -0.0289 | 49.8 % | 0.002 | -0.082 % |

R² over 0 betyr at modellen bommer mindre enn å bare gjette 0 % meravkastning. Med daglige aksjeavkastninger er selv 0,005 bra – de fleste ekte signaler er svake.

![Feil per uke](model_errors.png)

### Overtilpasning: treningsdata vs. ukjente data

| Modell | R² på treningsdata | R² ut-av-utvalget |
|---|---|---|
| Lineær: kun snitt-sentiment | 0.0001 | -0.0010 |
| Ridge: alle features | 0.0009 | -0.0135 |
| Gradient boosting (grunne trær) | 0.0717 | -0.0289 |

Stort gap = modellen har lært støy i treningsdataene som ikke gjentar seg.

## Kjente svakheter

- Scraperen ser bare de ~10 nyeste innleggene per aksje per kjøring, og GitHub hopper over noen timer. Travle dager er derfor underrepresentert.
- Tidspunkt er estimert fra «for N t siden» (presisjon ~1 time, «for N døgn siden» ~1 døgn). Vi bruker seneste mulige tidspunkt, så signaler kan komme en dag for sent, aldri for tidlig.
- Meravkastning = aksje minus indeks (ingen beta-justering). Aksjer med høy beta ser bedre ut i stigende marked.
- Kurser fra Yahoo Finance; noen småaksjer kan mangle eller ha hull.
- Ingen handelskostnader i long–short-tallet. Spread i småaksjer kan alene spise et svakt signal.
- Sentiment er scoret av en språkmodell – den kan feiltolke ironi og forum-slang.

_Dette er en analyse av historiske sammenhenger, ikke en kjøps- eller salgsanbefaling._
