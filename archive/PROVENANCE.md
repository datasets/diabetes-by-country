# Provenance

- World Health Organization, Global Health Observatory API, read 23 December 2026. Series published by WHO on 13 November 2024:
  - https://ghoapi.azureedge.net/api/NCD_DIABETES_PREVALENCE_CRUDE (adults aged 18 and over)
  - https://ghoapi.azureedge.net/api/NCD_DIABETES_PREVALENCE_AGESTD (the same, adjusted for age)
  - https://ghoapi.azureedge.net/api/NCD_DIABETES_TREATMENT_CRUDE (adults aged 30 and over with diabetes who take medicine for it)
  - https://ghoapi.azureedge.net/api/DIMENSION/COUNTRY/DimensionValues (country names)
- WHO's estimates come from the NCD Risk Factor Collaboration, "Worldwide trends in diabetes prevalence and treatment from 1990 to 2022", Lancet 2024, https://doi.org/10.1016/S0140-6736(24)02317-1
- `scripts/build.py` reads the API directly, so no copy is kept here.
- Terms: https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions, read 23 December 2026. Not an open licence. The key grant is to "use, reproduce, extract, download, copy, distribute, display" the data "for public health purposes", with attribution. Other alterations need WHO's written authorization, and use to promote a commercial enterprise is barred. Country names are kept as WHO writes them; figures are rounded to one decimal place.
