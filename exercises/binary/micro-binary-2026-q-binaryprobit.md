---
id: "micro-binary-2026-q-binaryprobit"
title: "Probit probabilities and marginal effects"
difficulty: "Standard"
type: "True/false with justification"
related: "latent"
source_exam: "MicroEc_2026Exam/Questions/Q_BinaryProbit.Rnw"
---

## Statement
For each assertion, decide whether it is true or false and justify your answer.

We consider a binary probit model:
$$
\mathbb{P}(y_i=1|\mathbf{x}_i) = \Phi(\boldsymbol\beta'\mathbf{x}_i),
$$
where $\Phi$ is the c.d.f. of the standard normal distribution. Equivalently, one can write
$$
y_i = \mathbb{I}_{\{y_i^*>0\}}, \qquad y_i^* = \boldsymbol\beta'\mathbf{x}_i + \varepsilon_i,
$$
with $\varepsilon_i \sim i.i.d.\;\mathcal{N}(0,1)$.



1. If $\beta_k>0$, then increasing $x_{i,k}$ (everything else equal) increases $\mathbb{P}(y_i=1|\mathbf{x}_i)$ for every $i$.

1. If $\boldsymbol\beta'\mathbf{x}_i = 0$, then $\mathbb{P}(y_i=1|\mathbf{x}_i)=0$.

1. If $\beta_k=0$, then changing $x_{i,k}$ while keeping the other regressors fixed has no effect on $\mathbb{P}(y_i=1|\mathbf{x}_i)$.

1. A probit model can generate fitted probabilities larger than 1 for some values of $\mathbf{x}_i$.

1. A probit model can be estimated by maximum likelihood.

