---
id: "micro-tobit-2025-q-tobit"
title: "Latent and observed outcomes"
difficulty: "Standard"
type: "True/false with justification"
related: "tobit"
source_exam: "MicroEc_2025Exam/Questions/Q_Tobit.Rnw"
---

## Statement
For each assertion, decide whether it is true or false and justify your answer.

We consider a tobit model where the observed variable is denoted by $y_i$ (for entity $i$) and the associated latent variable is given by:
$$
y_i^* = \boldsymbol\beta'**x**_i + \varepsilon_i,
$$
where $\varepsilon_i \sim \,i.i.d.\,\mathcal{N}(0,\sigma^2)$.

Data are censored from below at 0. That is, $y_i = y_i^*$ if $y_i^*>0$ and $y_i = 0$ otherwise.




1. We have $\mathbb{P}(y_i \ge y_i^*|**x**_i)=1$.

1. Under correct specification, identification, independent sampling and standard regularity conditions, the MLE of $\boldsymbol\beta$ is consistent.

1. If the estimation sample was infinite, the OLS estimate in the regression of $y_i$ on $**x**_i$ would be equal to $\boldsymbol\beta$.

1. We have $\mathbb{E}(y_i|**x**_i) < \beta'**x**_i$.

1. In a hypothetical survey, the recording rule is exactly $y_i=\max(0,y_i^*)$, with a correctly specified Gaussian latent income equation and no additional nonresponse. A Gaussian Tobit likelihood can represent this recording rule.

