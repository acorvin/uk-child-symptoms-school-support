# Verification

Run on 2026-12-08. `python3 -I verify/verify.py` repeats the automated checks: 19 checks, no failures.

## Pass 1: figures against their sources

- Family Resources Survey: sample sizes by age add to the all-people sample in all 11 years, and the child values match the publication page.
- Department for Education: the transcribed series reproduces three other statements on the same page (plans as 19.3% and 29.0% of students with SEN; SEN support count up 33.0% while students rose 4.2%).
- Journal article: values marked `text` were taken from the results section. The abstract prints end values 0.1 point higher (27.1%, 27.4%, 11.4%) and 11.4% for the 2009 emotional value. The difference does not change the outcome.

## Pass 2: independent recalculation

The ratios and verdicts were recalculated outside the notebook, with the school series ending in 2023/24, 2024/25 and 2025/26. No version gives a single verdict.

## Pass 3: wording and alternatives

- The three 2015 start values are not printed in the article. They were first read by eye from Figure 1, then replaced with values read from the coordinates of the vector plots in the supplement (15.3%, 14.9%, 10.0%; the eye readings were 15.3%, 14.8%, 9.9%). The same curves reproduce every printed value within 0.15 points. **The verdict is sensitive to these starts.** Shifting them by 0.3 points in every combination, which is less than their sampling uncertainty, gives Similar pace in 3 of 27 cases (hyperactivity start higher and conduct start lower) and no single verdict in the other 24. None gives Recognition rose faster. The earlier eye readings gave no single verdict in any combination.
- Reader text was checked for causal wording.

## Not verified

- No microdata, so the article's estimates cannot be reproduced.
- The supplement has no table of yearly values or intervals for them, so the 2015 starts carry no interval.
- The England mental health survey reports (NHS) were blocked to automated reading. Its figures come from an author's public slides and are context only.
- The wording and position of the questionnaire in each wave of Understanding Society were not audited.
- One reviewer, who also wrote the study.

## Departures from the rules

- "Plans or support" was clarified to mean either, before the symptom reports were read (`docs/rules.md`).
- The rules did not cover a ratio outside the similar band that fails the interval condition. It is labeled unresolved.
- Sensitivity versions with other school end years were added after seeing the results.
