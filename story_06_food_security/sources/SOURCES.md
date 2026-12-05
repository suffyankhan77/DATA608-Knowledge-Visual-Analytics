# Source register

1. **USDA ERS, ERR-358, Household Food Security in the United States in 2024**  
   https://ers.usda.gov/media/9161/err-358.pdf  
   Table 4 (report printed page 29): 2022–2024 3-year pooled state food insecurity and very low food security, 90% margins of error. Transcribed in `usda_state_2022_2024.csv`.  
   Tables 1a/1b, Figures 4–6: national 2024 household food insecurity, income-to-poverty groups, household composition, and child measures. Transcribed in national CSV files.  
   Caveat: USDA confidence comparisons are not identical to point-estimate rankings.

2. **USDA ERS, Key Statistics & Graphics**  
   https://www.ers.usda.gov/topics/food-nutrition-assistance/food-security-in-the-us/key-statistics-graphics  
   Definitions and policy interpretation; report is primary numerical source.

3. **Childhood Food Insecurity Trajectories and Adult Weight and Self-Reported Health (2025)**  
   https://pubmed.ncbi.nlm.nih.gov/40339828/  
   US longitudinal evidence on associations with self-reported health in young adulthood. The slide does not claim specific causal or employment estimates.

4. **Early Childhood Food Insecurity and Cardiovascular Health in Young Adulthood (2025)**  
   https://pmc.ncbi.nlm.nih.gov/articles/PMC12079562/  
   US longitudinal evidence on associations with cardiovascular health indicators in adulthood; observational and sample-specific.

5. **US Census Bureau, Poverty in States and Metropolitan Areas: 2024 (ACSBR-026)**
   https://www2.census.gov/library/publications/2025/demo/acsbr-026.pdf
   Appendix Table 1, printed pp. 11–12: 2024 poverty percent column for 50 states and DC, transcribed into `data/raw/acs_state_poverty_2024.csv`. Excludes Puerto Rico to match USDA coverage.

State-level correlations are unweighted descriptive comparisons, not causal estimates. See processed provenance.

## Additional evidence (accessed December 4, 2026)
- Lee et al. (2022). Adults Meeting Fruit and Vegetable Intake Recommendations — United States, 2019. MMWR 71:1–9. Table 3, point estimates by sex, age and income-to-poverty ratio. New Jersey excluded. https://www.cdc.gov/mmwr/volumes/71/wr/mm7101a1.htm
- Llobrera and Nuñez (2025). Nearly 2 Million Young Children in the U.S. Lived in Food-Insecure Households in 2023. CBPP Table 1, pooled 2014–2023 CPS-FSS estimates. NH, RI and VT suppressed. https://www.cbpp.org/research/food-assistance/nearly-2-million-young-children-in-the-us-lived-in-food-insecure
- Childhood Food Insecurity Trajectories and Adult Weight and Self-Reported Health (2025). Adjusted odds ratio and 95% confidence interval for high self-rated health at age 22. https://pubmed.ncbi.nlm.nih.gov/40339828/
- Bailey et al. (2020 working paper). Is the Social Safety Net a Long-Term Investment? NBER w26942. Abstract's standardized effect estimates for historical early-childhood Food Stamp access. https://www.nber.org/papers/w26942 ; published version DOI 10.1093/restud/rdad063.
