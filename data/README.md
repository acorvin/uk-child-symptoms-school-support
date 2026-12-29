# Data

All figures are openly published under the Open Government Licence v3.0. No UK Data Service data is held here.

| File | Source | Read |
|---|---|---|
| `raw/frs/ch4_disability.ods` | Family Resources Survey 2024 to 2025, disability tables, published March 26, 2026, https://assets.publishing.service.gov.uk/media/69b976d8a564b64fbe35ab74/ch4_disability.ods | 2026-12-08 |
| `frs_children_disabled.csv` | Table 4.1 of the file above, written by `scripts/extract_frs.py`. Percentages are published as whole numbers | 2026-12-08 |
| `frs_child_impairments_2024_25.csv` | Table 4.6 of the file above. Impairment types can overlap | 2026-12-08 |
| `dfe_sen_england.csv` | Transcribed from the chart on https://explore-education-statistics.service.gov.uk/find-statistics/special-educational-needs-in-england/2025-26 (published June 11, 2026, updated June 30, 2026). All schools in England, including independent schools | 2026-12-08 |
| `symptoms_published.csv` | Taxiarchi, Abel, Patalay, Neufeld, Demkowicz, Bai and Pierce, "Trends in mental health and behavioural outcomes in UK 10–15 year olds from 2009 to 2024", European Journal of Epidemiology, November 11, 2026, CC BY 4.0, https://doi.org/10.1007/s10654-026-01480-5. Self-reported SDQ, fitted yearly estimates with 95% intervals. Rows marked `supplement plot` come from `symptoms_fitted_from_supplement.csv` | 2026-12-08 |
| `raw/article/supplement.docx` | Supplement to the article above, https://static-content.springer.com/esm/art%3A10.1007%2Fs10654-026-01480-5/MediaObjects/10654_2026_1480_MOESM1_ESM.docx (1,988,642 bytes) | 2026-12-08 |
| `symptoms_fitted_from_supplement.csv` | Yearly fitted values read from the coordinates of the vector plots in the supplement by `scripts/read_figure.py` | 2026-12-08 |

Context only, not counted: Mental Health of Children and Young People in England, ages 7 to 16, probable disorder 12.1% (2017), 16.7% (2020), 17.8% (2021), 18.0% (2022), from slide 17 of https://ukdataservice.ac.uk/app/uploads/newlove-delgado2023-06-29.pdf (a public presentation, not UK Data Service data). No sample sizes or intervals were obtained, so it fails the rule for a counting series.
