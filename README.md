About one in seven adults worldwide had diabetes in 2022, up from one in sixteen in 1990. In Pakistan it was one in four. This dataset gives the share of adults with diabetes, and the share of them who are treated, for 199 countries and territories each year from 1990 to 2022.

## What stands out

- **Diabetes has more than doubled in a generation.** It went from 6% of the world's adults in 1990 to 15% in 2022. Part of the rise is because people live longer, but it also doubled after adjusting for age.
- **It is no longer a rich-country disease.** The share is highest in lower-middle-income countries, at 18%, against 13% in high-income ones.
- **A few countries have held it back.** In France, Denmark and Spain the share is about where it was in 1990.
- **Most people with diabetes are not treated.** Worldwide 40% of those aged 30 and over take medicine for it. In low-income countries it is 27%, and in high-income countries 64%.

## Data

`data/diabetes.csv` has one row per place, year and sex.

- `diabetes_percent`: percentage of adults aged 18 and over with diabetes. This is the plain answer to "how many adults have it?".
- `diabetes_percent_age_adjusted`: the same, as if every country had the same mix of ages. Use this one to compare countries, because old populations have more diabetes.
- `treated_percent`: of adults aged 30 and over with diabetes, the percentage taking medicine for it.

Each figure has a `_low` and a `_high`, the range the true value probably lies in. `area_type` is `country`, or `group` for the world and the World Bank's income groups.

## Caveats

- **These are estimates, not counts.** Researchers combined 1,108 surveys that tested people's blood. Many countries had few surveys or none, and their figures are filled in from similar countries. The ranges can be wide: 20% to 34% for Pakistan in 2022.
- **It includes people who do not know they have diabetes.** So the figures are higher than counts of patients.
- **All types of diabetes are counted together.**
- **Other sources differ.** The International Diabetes Federation uses other methods and ages, so do not mix its figures with these.

## Source and licence

World Health Organization, Global Health Observatory, Prevalence of diabetes and Diabetes treatment coverage, 2024, accessed 23 December 2026, with thanks to the countries that provided the underlying data. The estimates are by the [NCD Risk Factor Collaboration, Lancet 2024](https://doi.org/10.1016/S0140-6736(24)02317-1).

This is not an open licence. [WHO's data terms](https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions) allow use and copying for public health purposes, with credit. They do not allow use to promote a business or its products, or anything that suggests WHO's endorsement, and they ask for permission before the data is changed. We chose three of WHO's series, rounded them to one decimal place and shortened some country names. WHO has not endorsed this dataset.

## Upkeep

Updated annually at most: WHO revises these estimates every few years. A GitHub Actions job looks every quarter, runs `python3 scripts/build.py` and a data check, and commits if the figures changed. The figures above are from WHO's release of November 2024.
