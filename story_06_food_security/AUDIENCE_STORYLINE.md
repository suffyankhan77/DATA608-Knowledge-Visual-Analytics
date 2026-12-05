# Story 6: Food insecurity is not an elsewhere problem

**Student:** Muhammad Suffyan Khan  
**Course:** DATA 608: Knowledge and Visual Analytics  
**Audience:** US state legislators, legislative staff, and public-policy stakeholders.  
**Storytelling framework:** Problem → Evidence → Distribution of harm → Consequences → Actions.  
**Call to action:** Prioritize and evaluate targeted food-support programs based on measured household needs, with special care for children and vulnerable household groups.

## Story architecture and slide-by-slide speaker notes

1. **Opening with data.** In 2024, 13.7% of US households experienced food insecurity. The issue is domestic, measurable, and policy-relevant. This is a household—not population-person—percentage.
2. **Define severity.** Explain 13.7% food insecurity versus 5.4% very low food security. The latter reports disrupted eating patterns and reduced intake; it does not directly quantify starvation.
3. **Geography.** Show each state plus DC on a common 2022–24 basis; Arkansas 19.4% vs North Dakota 9.0%. Do not assume all differences are statistically significant.
4. **Statistical caution.** Six states are significantly above the US rate: Arkansas, Kentucky, Louisiana, Mississippi, Oklahoma, Texas. Error bars are 90% MOE for individual estimates.
5. **Poverty disparity.** USDA reports 39.4% food insecurity among households below the poverty line versus 7.9% for incomes >=185% of that line, a nearly 5x difference. This is a national cross-sectional association and not a state poverty correlation.
6. **Who faces risk?** Female-headed no-spouse households show 36.8%; male-headed no-spouse 23.8%; households with children 18.4%. These are household-composition categories, not independent male/female individual outcomes.
7. **Children.** Distinguish 18.4% food insecurity in households with children, 9.1% with food insecurity **among children**, and 0.9% with **very low food security among children**.
8. **Severity correlation.** Scatterplot of state total food insecurity versus state very low food security is a descriptive association between nested USDA measures, not a poverty correlation. Do not imply causality.
9. **Very low food security.** Kentucky is estimated highest at 9.0% pooled; distinguish point estimate from significant pairwise difference.
10. **Life course.** US cohort studies associate childhood food insecurity with selected young-adult health outcomes. Outcomes are heterogeneous; there is NO basis to claim all affected children need adult support.
11. **Policy recommendations.** Prioritize geographically and demographically targeted need; ensure access to child-related nutrition assistance; monitor and evaluate. These are policy recommendations, not estimated effects.
12. **Closing with data.** Repeat key disparity, use a precise action request, and disclose limitations.
13. **Sources.** Cite the primary USDA report and longitudinal research; offer Methods PDF for all caveats.

## Visual design rules

- One distinct takeaway per chart, with directly visible value labels or annotations.
- Cohesive navy / teal / coral palette; coral emphasizes higher hardship.
- Ranking, uncertainty, subgroup comparison, and scatter plots are chosen to serve different analytic questions.
- Same metric/unit is shown consistently; 2024 national estimates never mislabeled as 2022–24 state estimates.
- No unsupported causal claims or proxies for malnutrition/starvation.

## Source URLs
- USDA ERS, ERR-358: https://ers.usda.gov/media/9161/err-358.pdf
- USDA food security: https://www.ers.usda.gov/topics/food-nutrition-assistance/food-security-in-the-us/key-statistics-graphics
- Childhood food insecurity and young adult health: https://pubmed.ncbi.nlm.nih.gov/40339828/
- Cardiovascular health follow-up: https://pmc.ncbi.nlm.nih.gov/articles/PMC12079562/

## December 4 revision
A new slide immediately after the national poverty gap shows the state-level ACS–USDA correlation (Pearson r=0.666 for food insecurity and 0.584 for very low food security). The remaining original slides follow in sequence. This is ecological evidence, not causation.

## Expanded evidence sequence
The revised deck retains the data-led opening and ends with a dedicated conclusion. After state and poverty evidence, it adds national age categories, state nutrition by sex/age/income, an exploratory cross-period dietary correlation, early-childhood state estimates, and published adult health and economic outcomes. Policy options and references precede the concluding takeaway. Dietary shortfall and severe household hardship are not clinical malnutrition or starvation; adult outcomes are not deterministic. The standalone notebook reproduces all figures.
