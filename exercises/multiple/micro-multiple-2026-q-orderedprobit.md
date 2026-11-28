---
id: "micro-multiple-2026-q-orderedprobit"
title: "Ordered probit probabilities"
difficulty: "Standard"
type: "True/false with justification"
related: "ordered-case"
source_exam: "MicroEc_2026Exam/Questions/Q_OrderedProbit.Rnw"
---

## Statement
For each assertion, decide whether it is true or false and justify your answer.

We consider an ordered probit model with four outcomes, $y_i \in \{1,2,3,4\}$:
$$
\mathbb{P}(y_i=j|\mathbf{x}_i)=\mathbb{P}(\alpha_{j-1}<y_i^*<\alpha_j),
$$
where
$$
y_i^*=\boldsymbol\beta'\mathbf{x}_i+\varepsilon_i, \qquad \varepsilon_i\sim i.i.d.\;\mathcal{N}(0,1),
$$
with $\alpha_0=-\infty$ and $\alpha_4=+\infty$. Normalize the latent intercept to zero, since the thresholds are freely estimated. Consider changes in nonconstant regressors.



1. We necessarily have $y_i = y_i^*$ when $y_i^*>0$.

1. If $\beta_k>0$, then an increase in $x_{i,k}$ decreases $\mathbb{P}(y_i\le j|\mathbf{x}_i)$ for every $j \in \{1,2,3\}$.

1. If $\beta_k>0$, then an increase in $x_{i,k}$ necessarily decreases $\mathbb{P}(y_i=4|\mathbf{x}_i)$.

1. This model is naturally suited to study transportation mode choice among car, train, bus, and bicycle when these alternatives have no natural ranking.

1. The thresholds must satisfy $\alpha_1<\alpha_2<\alpha_3$.

