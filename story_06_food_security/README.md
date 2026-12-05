# DATA 608 — Story 6 | Food Security and Nutrition in the US
Muhammad Suffyan Khan | Fall 2026

## Reproduce the analysis
Open the project root in VS Code, select your existing data608 Python environment, install `python -m pip install -r requirements.txt` if necessary, then Run All in `notebooks/Story6_Food_Security_Analysis.ipynb`. All source tables are included, so analysis works offline. The notebook generates processed CSVs, provenance and 17 charts. It does not generate or alter PowerPoint or PDFs. No scripts folder is required.

## Project structure
- data/raw: published aggregate input tables (not original survey records).
- data/processed: merged data, correlations, provenance and evidence tables.
- figures: 17 reproducible PNGs.
- notebooks: executed standalone analysis.
- presentation: editable 21-slide AI-assisted presentation draft for personal review.
- submission: matching presentation PDF and methods document.
- sources, audience/storyline, AI disclosure: supporting documentation.

## Findings and limitations
Pearson r=0.666 for poverty versus food insecurity and r=0.584 for poverty versus very low food security (51 jurisdictions). The exploratory cross-period correlation between 2024 poverty and 2019 low-income vegetable intake shortfall is r=0.253 (50 jurisdictions). These associations are ecological, unweighted and noncausal. CDC nutrition data cover adult sex and age groups in 49 states and DC; CBPP child household-exposure data cover 48 jurisdictions. Direct clinical malnutrition/starvation and state-level individual food insecurity by sex and full age bands are not established. Historical longitudinal estimates are published estimates, not original causal analysis or predictions of individual dependence. Review against instructor requirements and AI policy before submitting.
