---
id: "micro-tobit-2026-q-censoringselection"
title: "Censoring and truncation"
difficulty: "Standard"
type: "True/false with justification"
related: "tobit"
source_exam: "MicroEc_2026Exam/Questions/Q_CensoringSelection.Rnw"
---

## Statement
For each assertion, decide whether it is true or false and justify your answer.

Consider the latent-variable model
$$
y_i^* = \mathbf{x}_i'\boldsymbol\beta + \varepsilon_i,
$$
with $\varepsilon_i \sim i.i.d.\;\mathcal{N}(0,\sigma^2)$. We distinguish two cases:



1. left-censoring at 0: $y_i=y_i^*$ if $y_i^*>0$ and $y_i=0$ otherwise;

1. left-truncation at 0: $y_i=y_i^*$ if $y_i^*>0$ and the observation is missing otherwise.

1. In the Gaussian Tobit model, the error term $\varepsilon_i$ is assumed to be normally distributed.

1. In the censored Gaussian Tobit model, increasing $\mathbf{x}_i'\boldsymbol\beta$ increases the probability that the observed outcome is strictly positive.

1. Under left truncation at 0, the conditional mean of the observed outcomes is generally smaller than $\mathbf{x}_i'\boldsymbol\beta$.

1. Tobit censoring and sample-selection problems are conceptually identical, so the same model should always be used.

1. In the censored Gaussian Tobit model, OLS regression of the observed $y_i$ on $\mathbf{x}_i$ is always consistent for $\boldsymbol\beta$.

