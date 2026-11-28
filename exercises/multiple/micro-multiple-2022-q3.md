---
id: "micro-multiple-2022-q3"
title: "Multinomial logit probabilities"
difficulty: "Standard"
type: "True/false with justification"
related: "MNL"
source_exam: "MicroEc_2022Exam/Rcodes2022_OLD/Questions/Q3.Rnw"
---

## Statement
For each assertion, decide whether it is true or false and justify your answer.

We consider a situation where the endogenous variable $y_i$ can take $J$ different values: $1,2\dots,$ or $J$. The probabilities $\mathbb{P}(y_i=j|**x**_i)$ are given by $g_j(**x**_i;\theta)$, with:

$$
g_j(**x**_i;\theta_j)=\frac{\exp(\theta_j'**x**_i)}{\sum_{k=1}^J \exp(\theta_k'**x**_i)}.
$$

Normalize one alternative-specific parameter vector to zero to identify the multinomial logit when applicable.




1. We have that $\sum_{j=1}^J g_j(**x**_i;\theta_j)=1$ for any $**x**_i$.

1. This model is called multinomial probit

1. The ratio $\mathbb{P}(y_i=j|**x**_i)/\mathbb{P}(y_i=k|**x**_i)$ does not depend on $\theta_p$ (with $p \ne j$ and $p \ne k$).

1. The model mechanically implies that $\mathbb{P}(y_i=j|**x**_i) < \mathbb{P}(y_i=j+1|**x**_i)$.

1. The specification of the $g_j$ functions can be obtained in a context where agent $i$ selects $j$ to get the highest utility $U_{i,j}$ among $\{U_{i,1},\dots,U_{i,J}\}$, with
   $$
   U_{i,j} = V_{i,j} + \varepsilon_{i,j},
   $$
   where $V_{i,j} = \theta_j'**x**_i$ and the $\varepsilon_{i,j}$ are independently drawn from Gumbel distributions.

