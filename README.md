# Symptoms in UK Children and School Support in England Since 2015

Whether the symptoms children report have risen as fast as official recognition of disability and special educational needs since about 2015. The analysis is in [`notebooks/01_pace_comparison.ipynb`](notebooks/01_pace_comparison.ipynb).

## The problem

More students in England have an Education, Health and Care plan or special educational needs (SEN) support than ten years ago. I wanted to know whether the symptoms children report have risen at the same pace, or whether recognition has moved ahead of them.

## What I did

I took three kinds of openly published figures: school support from the Department for Education, the share of children reported as disabled from the Family Resources Survey, and emotional problems, hyperactivity and conduct problems reported by young people aged 10 to 15 in a 2026 journal article. I compared how much each had grown, as the latest value divided by the starting one. I wrote the rules for a verdict in [`docs/rules.md`](docs/rules.md) before downloading any table, although I had already seen some headline values on the source pages.

I then checked the figures against their sources, recalculated the ratios and verdicts outside the notebook, and tried other end years and starting values. The checks are in [`docs/verification.md`](docs/verification.md).

## What it found

- The published figures cannot say whether symptoms or recognition rose faster, because the three symptom measures disagree.
- Emotional problems rose from about 15% in 2015 to 27% in 2024, and hyperactivity from about 15% to 27%. Conduct problems moved from about 10% to 11%.
- Students in England with a plan or SEN support rose from 14.4% in 2015/16 to 20.8% in 2025/26.
- Students with an Education, Health and Care plan rose from 2.8% to 6.0%, a larger relative rise than any symptom measure.
- Shifting the 2015 starting values by 0.3 points, which is less than their sampling uncertainty, gives a similar pace for all three symptom measures in 3 of 27 combinations. None of the combinations shows recognition rising faster than all of them.

![Change in each series](figures/pace.png)

## Data

| Layer | Source | Notes |
|---|---|---|
| School support, 2015/16 to 2025/26 | Department for Education, Special educational needs in England 2025/26 | All schools in England, transcribed from the published chart |
| Disability, 2014/15 to 2024/25 | Family Resources Survey, disability tables | UK, reported by parents, published as whole percentages |
| Symptoms, 2009 to 2024 | Taxiarchi and others, European Journal of Epidemiology, 2026 | UK, ages 10 to 15, self-reported Strengths and Difficulties Questionnaire |

The survey table and the article supplement are in `data/raw`, and [`data/README.md`](data/README.md) gives the address of every file. The government figures are used under the Open Government Licence v3.0, and the article and its supplement under [CC BY 4.0](https://doi.org/10.1007/s10654-026-01480-5). No UK Data Service data is used or included.

## Method

- **Window.** From 2015, or the 2015/16 school year, to the latest year each series has.
- **Measure.** The latest value divided by the starting value. Levels are not compared across sources.
- **Recognition.** Students with either a plan or SEN support.
- **Similar pace.** The ratio of the two rises is between 0.8 and 1.25.
- **Faster.** One rise exceeds the other by at least a quarter, including at the less favorable end of the symptom interval.
- **Cannot tell.** The symptom measures point to different verdicts.
- **Starting values.** The article does not print the 2015 values, so I read them from the vector plots in the supplement. The same curves reproduce every printed value within 0.15 points.

## Limitations

- The three sources describe different children, so nothing here shows whether a child with symptoms is the child who gets support.
- The school figures cover England, while the symptom and disability figures cover the UK.
- I did not have the individual records, so the article's estimates cannot be reproduced.
- The 2015 starting values have no published interval, and the verdict is sensitive to them.
- One person wrote and checked the study.
- Nothing here identifies a cause, and none of it is medical advice.

## Run it

```
pip install -r requirements.txt
python3 -I scripts/extract_frs.py
python3 -I scripts/read_figure.py
jupyter nbconvert --to notebook --execute --inplace notebooks/01_pace_comparison.ipynb
python3 -I verify/verify.py
```

## License

The code is under the MIT License (`LICENSE`). The text, charts and figures are under CC BY 4.0 (`LICENSE-TEXT.md`). The source data keeps the licenses listed above.
