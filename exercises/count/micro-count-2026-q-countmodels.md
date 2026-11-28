---
id: "micro-count-2026-q-countmodels"
title: "Dispersion and excess zeros"
difficulty: "Standard"
type: "True/false with justification"
related: "poisson-model"
source_exam: "MicroEc_2026Exam/Questions/Q_CountModels.Rnw"
---

## Statement
For each assertion, decide whether it is true or false and justify your answer.

We want to model a count variable $y_i$ such as the number of doctor visits during a year. Consider first the Poisson regression model
$$
y_i|\mathbf{x}_i \sim \mathcal{P}(\mu_i), \qquad \mu_i=\exp(\boldsymbol\beta'\mathbf{x}_i).
$$
Suppose the data display a conditional variance much larger than the conditional mean, as well as many zeros.



1. In the Poisson model, $\mathbb{V}ar(y_i|\mathbf{x}_i)=\mathbb{E}(y_i|\mathbf{x}_i)=\mu_i$.

1. A negative binomial model can accommodate a conditional variance larger than the conditional mean by introducing an additional parameter.

1. In the Poisson model, a one-unit increase in $x_{i,k}$ changes $\mathbb{E}(y_i|\mathbf{x}_i)$ by exactly $\beta_k$ units for every observation.

1. Hurdle and zero-inflated count models are exactly the same model, written with different names.

1. If $\beta_k>0$, then increasing $x_{i,k}$ (everything else equal) decreases the probability of observing zero events.

