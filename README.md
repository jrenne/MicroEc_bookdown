# Micro-Econometrics — November 2026 revision

Course notes by Jean-Paul Renne. Seven teaching chapters cover regression,
panel data, estimation, binary choice, multiple choice, censoring/selection,
and counts. Sources produce an HTML book and an Arial-style PDF in `docs/`.

## Use the examples in RStudio

Install the course's data package once from the Console:

```r
install.packages("remotes")
remotes::install_github("jrenne/AEC@v0.2.0", upgrade = "never")
```

At the start of each session, load it with `library(AEC)`.

## Rebuilding or editing the book

Open `MicroEc_bookdown.Rproj` from the source project in RStudio. Run in its Console:

```r
source("scripts/setup.R")
source("scripts/build.R")
```

The build uses R 4.5.1, Pandoc and XeLaTeX, with the recorded versions in
`renv.lock` and the supplied AEC archive. Outputs are written to `docs/`.
On macOS the build discovers RStudio's bundled Pandoc.

The computationally demanding cubic shrinkage application uses a local knitr
cache under `.course-cache/`; deleting that directory forces recalculation.
Training/evaluation splits and cross-validation folds match the EcoStat source
application. The training-only feature comparison is reproduced by
`scripts/check-credit-shrinkage-specifications.R`; its recorded results live in
`scripts/validation/credit-shrinkage-specifications.csv`.

## Editions and presentation

The two switches in `index.Rmd` apply throughout the book:

```yaml
params:
  show_solutions: false
  show_code_in_pdf: false
```

HTML retains the R code with folding. Definitions, results, examples, exercises
and recaps have shared semantic styles in HTML and PDF. Model tables adapt to
the output format. Random seeds derive from named chunks; explicit seeds in an
application take precedence. Chunk errors stop the build.

With solutions disabled, private files are never read. With solutions enabled,
`scripts/build.R` stages the entire build outside the public repository, under
`../Instructor_materials/Microeconometrics/`, and writes the instructor book in
its `Textbook/` subdirectory. An explicit `MICROEC_INSTRUCTOR_DIR` override can
select another private folder outside this repository. Reset the switch to
`false` after an instructor build. Never publish the private folder.

## Exercises and data

The bank contains 15 exercises: 2 regression foundations, 2 panel, 2 estimation,
2 binary, 3 multiple choice, 2 censoring/selection, and 2 count. Statements and
metadata are maintained individually under `exercises/`; every file records its
exam source (2022, 2023, 2025 or 2026). The two regression exercises are analytical
adaptations of panel/count exam assertions. Students must justify each answer.
Private hints and solutions are stored in the sibling instructor folder.

Exam originals are unchanged. Editorial adaptations clarify exogeneity,
identification, three versus two restrictions in the 2025 logit question, and
censoring assumptions. The 2022 LR solution corrects both a rejection sentence
and the five degrees of freedom for comparison with a constant-only model.

Shared applications and mathematical material are adapted from the current
EcoStat course sources. Their data appendix records sources, units, coverage,
and identification limits. Historical Fishing, TravelMode, Mroz87 and German health-survey
applications use the versions distributed in recorded R packages. Ordered
outcomes and the Tobit censoring mechanism use labelled simulations. Missing
wages due to nonparticipation are treated as selection, not mechanically as
censoring at zero. The supplementary data section documents these distinctions.
AEC's data-source and copyright notices and third-party data terms continue to
apply independently of the course's presentation.

The count application now uses the documented `COUNT::badhealth` survey extract, with 1,127 German respondents in 1998.

The Poisson chapter distinguishes QML scores from nonlinear least squares and
conditional from unconditional dispersion. The ordered-probit chapter records
location/scale normalizations and uses the correct minus sign in probability
derivatives. Existing GEV simulations are retained in the appendix.

## Verification

```sh
python3 scripts/check-course.py
Rscript --vanilla scripts/check-companion.R
```

The consistency check examines rendered internal links, source labels and the
exercise bank, and verifies that public output excludes private answer markers.
A successful compilation alone does not constitute a scientific audit of every
result in the historical chapters. Builds are local and do not push or publish.
