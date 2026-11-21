# DATA 608 — Story 5: Earth's Temperature and Cyclonic Storms

**Student:** Muhammad Suffyan Khan  
**Course:** DATA 608 Knowledge and Visual Analytics, Fall 2026  
**Instructor:** Peter Kowalchuk  
**Due:** November 22, 2026, 11:59 PM Eastern  
**Audience:** High-school Earth science students (nontechnical)

## What the pipeline calculates

1995–2024 (30 whole years): NASA GISTEMP global temperature anomalies; NOAA IBTrACS Atlantic hurricane-strength storms and West Pacific typhoon-strength storms (≥64 knots; unique storm SID); mean of each storm's seasonal peak `USA_WIND`; NOAA SPC U.S. all-tornado and F/EF2+ tornado counts using unique NOAA `om` identifiers when available. Year-aligned Pearson, Spearman and first-difference correlations. No numerical conclusions are printed without complete underlying observations.

## Project organization

- `scripts/analyze_story5.py`: official data downloads, schema checks, metrics, figures and provenance
- `notebooks/Story5_Temperature_Storms_Analysis.ipynb`: notebook runs the pipeline and shows saved results
- `presentation/`:  PowerPoint validated final appears after run
- `submission/`: presentation  PDF and explanatory methods PDF
- `figures/`: six `.png` results created **only after real-data analysis**
- `sources/SOURCES.md`: exact links, definitions, caveats and references
- `AUDIENCE_STORYLINE.md`: explicit professor-required audience/storytelling explanation
- `AI_USE_DISCLOSURE.md`: academic AI disclosure and verification responsibilities


## Scientific caution

The assignment introduction proposes that rising Earth temperature increases storms. Treat that as a hypothesis to investigate, **not as a conclusion**. Global temperature and regional cyclone activity can have shared time trends, and tornado reporting changed substantially. This study is descriptive, observational and not causal; individual basins must not be presented as global totals. F/EF rating comparison spans a 2007 scale change. Changes in tornado detection can affect trends.
