---
id: "micro-multiple-2025-q-ordered"
title: "Thresholds and ordered outcomes"
difficulty: "Standard"
type: "True/false with justification"
related: "ordered-case"
source_exam: "MicroEc_2025Exam/Questions/Q_ordered.Rnw"
---

## Statement
Assume ordered thresholds, unit latent error variance, and no free latent intercept. Interpret job choice below as a choice between unranked occupations.

For each assertion, decide whether it is true or false and justify your answer.

We consider an ordered-probit model where, for $j = 1,\dots,J$:
$$
\mathbb{P}(y_{i}=j|\mathbf{x}_{i}) = \mathbb{P}(\alpha_{j-1}<y_i^*<\alpha_j),
$$
with 
$$
y_i^* = \boldsymbol\theta'\mathbf{x}_{i} + \varepsilon_i,\quad \varepsilon_i\sim i.i.d.\;\mathcal{N}(0,1).
$$
and with $\alpha_0 \rightarrow - \infty$, and $\alpha_J \rightarrow + \infty$.



1. We can estimate the model parameters (the entries of $\boldsymbol\theta$ and the $\alpha_j$'s) by Maximum Likelihood Estimation (MLE).

1. Everything else equal, an increase in $y_i^*$ results in a strict increase in the $J$ probabilities $\mathbb{P}(y_{i}=j|\mathbf{x}_{i})$ (i.e., for $j = 1,\dots,J$).

1. It is relevant to use this framework to model job choice.

1. This model is valid only if $J>3$.

1. We have $\mathbb{P}(y_{i}=j|\mathbf{x}_{i})=\Phi(\alpha_j - \boldsymbol\theta'\mathbf{x}_{i}) - \Phi(\alpha_{j-1}-\boldsymbol\theta'\mathbf{x}_{i})$, where $\Phi$ is the cumulative distribution function (CDF) of $\mathcal{N}(0,1)$.

