---
id: "micro-panel-2026-q-panelmethods"
title: "Within transformation and random effects"
difficulty: "Standard"
type: "True/false with justification"
related: "FixedEffect"
source_exam: "MicroEc_2026Exam/Questions/Q_PanelMethods.Rnw"
---

## Statement
For each assertion, decide whether it is true or false and justify your answer.

We consider the panel regression model
$$
y_{i,t} = \mathbf{x}_{i,t}'\boldsymbol\beta + \alpha_i + \varepsilon_{i,t},
$$
where $i \in \{1,\ldots,n\}$ indexes individuals and $t \in \{1,\ldots,T\}$ indexes time periods. Assume that the individual effect $\alpha_i$ may be correlated with $\mathbf{x}_{i,t}$.

Assume strict exogeneity of the idiosyncratic error conditional on the complete regressor history and the individual effect, independent entities, and full rank of the within regressors. Asymptotics are for $n\to\infty$ at fixed $T$.



1. If $\alpha_i$ is correlated with $\mathbf{x}_{i,t}$, pooled OLS is generally inconsistent for $\boldsymbol\beta$.

1. In a fixed-effects regression, regressors that are constant over time for a given individual cannot be separately identified.

1. In a fixed-effects regression, subtracting individual-specific means removes $\alpha_i$ from the model.

1. If $\alpha_i$ is correlated with $\mathbf{x}_{i,t}$, the random-effects estimator remains consistent.

1. The Hausman test is designed to compare pooled OLS and the fixed-effect (LSDV) estimator only.

