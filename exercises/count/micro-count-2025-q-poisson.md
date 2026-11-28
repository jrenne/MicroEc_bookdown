---
id: "micro-count-2025-q-poisson"
title: "Poisson goals and probabilities"
difficulty: "Standard"
type: "True/false with justification"
related: "poisson-model"
source_exam: "MicroEc_2025Exam/Questions/Q_Poisson.Rnw"
---

## Statement
For each assertion, decide whether it is true or false and justify your answer.

We want to model the number of goals scored during a soccer match. Observations are gathered in vector $**y** = [y_1,\dots,y_n]'$. We consider the following Poisson model:
$$
y_i|w_i,z_i \sim\,i.i.d.\,\mathcal{P}[\exp(\beta_0 + \beta_1 w_i + \beta_2 z_i)],
$$
where $w_i$ and $z_i$ are two explanatory variables.



1. We have $\mathbb{P}(y_i>0|w_i,z_i)=1-\exp(-\exp(\beta_0 + \beta_1 w_i + \beta_2 z_i))$.

1. If $\beta_2>0$ then, everything else equal, an increase in $z_{i}$ results in an increase in $\mathbb{E}(y_i|w_i,z_i)$.

1. This model is valid only if $w_i$ and $z_i$ take integer values.

1. In such a model, we have $\mathbb{V}ar(y_i | w_i,z_i) > \mathbb{E}(y_i | w_i,z_i)$.

1. If $\beta_0 + \beta_1 w_i + \beta_2 z_i=0$, then $\mathbb{P}(y_i=0|w_i,z_i)=1$.

