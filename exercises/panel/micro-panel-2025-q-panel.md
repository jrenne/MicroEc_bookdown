---
id: "micro-panel-2025-q-panel"
title: "Choosing fixed or random effects"
difficulty: "Standard"
type: "True/false with justification"
related: "RandomEffect"
source_exam: "MicroEc_2025Exam/Questions/Q_Panel.Rnw"
---

## Statement
For each assertion, decide whether it is true or false and justify your answer.

We consider the panel regression model 
$$
    y_{i,t} = \mathbf{x}_{i,t}'\boldsymbol\beta + \alpha_i + \varepsilon_{i,t}.
$$
with $t \in \{1, \ldots, T\}$ indexing the time period and $i \in \{1, \ldots, n\}$ indexing the individuals. $\mathbf{x}_{i,t}$ is a vector of time-varying regressors for individual $i$ in period $t$ and $\boldsymbol\beta$ denotes the associated coefficients. $\alpha_i\neq 0$ is a time-constant unobserved individual effect that has a non-zero correlation with $\mathbf{x}_{i,t}$. $\varepsilon_{i,t}$ is an independent, time-varying error term that satisfies $\varepsilon_{i,t} \sim \mathcal{N}(0,1)$.

Assume strict exogeneity of the idiosyncratic error conditional on the complete regressor history and the individual effect, independent entities, and full rank of the within regressors. Asymptotics are for $n\to\infty$ at fixed $T$.


  
1. The fixed-effect (or LSDV) estimator consistently estimates $\boldsymbol\beta$.

1. The random-effect estimator consistently estimates $\boldsymbol\beta$.

1. When we do not know whether $\alpha_i$ is correlated to $\mathbf{x}_{i,t}$, the Hausman test can be used to determine the preferred estimator (between the random-effect and the fixed-effect, or LSDV, estimator).

1. The time-varying error term $\varepsilon_{i,t}$ is not correlated to $y_{i,t}$.

1. Random effects regression imposes weaker assumptions on the joint error term $\alpha_i + \varepsilon_{i,t}$ than fixed effects regression.

