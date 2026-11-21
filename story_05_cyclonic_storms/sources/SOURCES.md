# Authoritative sources, data definitions and provenance

**Analysis time window:** 1995–2024 inclusive (30 annual observations). No incomplete 2026 records; same 30 years for all sources.

## NASA — global temperature
Dataset: NASA GISS GISTEMP version 4; global land-ocean temperature anomaly relative to 1951–1980 mean (°C).
https://data.giss.nasa.gov/gistemp/
Raw CSV: https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv
Variables: `Year`, annual `J-D`; be careful: **recent NASA CSV stores anomalies directly in Celsius rather than hundredths**. Pipeline auto-detects scale and validates plausible range. `temp_anomaly_c` is annual *global* mean anomaly, not ocean temperature.

## NOAA IBTrACS — hurricanes and typhoons
NCEI explanation: https://www.ncei.noaa.gov/products/international-best-track-archive
Dataset: IBTrACS v04r01, since1980 subset.
Raw CSV: https://www.ncei.noaa.gov/pub/data/ibtracs/v04r01/access/csv/ibtracs.since1980.list.v04r01.csv
Reference: Knapp et al., International Best Track Archive for Climate Stewardship, NOAA NCEI, https://doi.org/10.25921/82ty-9e16.
Variables: `SID` unique storm identifier, `SEASON` basin season, `BASIN` = NA (North Atlantic) or WP (West Pacific), `USA_WIND` = NOAA-provided 1-min sustained wind estimate in knots, when available. Collapse track position records per SID to annual storm maximum. Strong storms: max USA_WIND ≥64 kt. Intensity: mean peak wind of qualifying storms. Not a global cyclone count; blank wind observations are not zero-wind storms. Note variation in IBTrACS agency coverage; review missingness and revisions.

## NOAA SPC — U.S. tornadoes
NOAA SPC severe weather database: https://www.spc.noaa.gov/wcm/
Preferred archival CSV: https://www.spc.noaa.gov/wcm/data/1950-2024_actual_tornadoes.csv
Documented archived mirror fallback (original records attributed to NOAA SPC):
https://huggingface.co/datasets/aerostratospheric/spc-tornado-history/resolve/main/1950-2024_actual_tornadoes.csv
This mirror is used only if official SPC archived file fails; metadata documents extraction 2026-09-18. Standard records: `yr` event year, `mag` F/EF magnitude, `om` event identifier; deduplicate repeated path segments where `om` is available. Strong tornadoes: magnitude ≥2, comparing F2 and EF2 categories with explicit scale-change limitations (U.S. adopted Enhanced Fujita scale in 2007). All tornado reports are vulnerable to improved spotting, radar, population, and reporting practices. Tornadoes are distinct from tropical cyclones.

## Analysis limitations
- Correlation between global annual temperature and local/regional storm counts does not establish causality.
- Shared trends can inflate correlations: first-difference correlation is a simple sensitivity check, not a causal method.
- 30 years is a small climate sample; interannual oscillations and multiple meteorological drivers matter.
- A positive/negative association for one basin cannot be generalized to all storms globally.
- NOAA original files are periodically revised; `data/processed/provenance.json` records exact source checksums after a real-data run.
- Distinguish sustained wind speed (knots) from hurricane damage or tornado EF categories. Year-on-year estimates are not directly interchangeable across different data instruments.

## Consulted official references
- NASA GISS GISTEMP v4 landing page, https://data.giss.nasa.gov/gistemp/
- NOAA NCEI IBTrACS, https://www.ncei.noaa.gov/products/international-best-track-archive
- NOAA SPC, https://www.spc.noaa.gov/wcm/
