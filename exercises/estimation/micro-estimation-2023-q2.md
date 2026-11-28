---
id: "micro-estimation-2023-q2"
title: "Two restrictions in a logit likelihood"
difficulty: "Standard"
type: "True/false with justification"
related: "TestMLE"
source_exam: "MicroEc_2023Exam/Rcodes2023/Questions/Q2.Rnw"
---

## Statement
For each assertion, decide whether it is true or false and justify your answer.

We estimate a binary logit model involving 4 explanatory variables (including a constant, $\theta_1$). Estimated parameters are gathered in vector $\theta$. We obtain a maximum log-likelihood of  $-250$. This model is called Model A.

We subsequently estimate the same model under the following two restrictions: $\theta_2=\theta_3=\theta_4$. We then obtain a (constrained) maximum value of the log-likelihood of $-255$. This restricted model is called Model B.

Finally, we estimate a model containing only a constant, and we obtain a maximum log-likelihood of $-257$. This model is called Model 0.



1. If we use a likelihood ratio test to compare Models A and B, we reject the restricted model (i.e. Model B) at the 1\% significance level (i.e. for a test size---probability of type I error---of 1\%).

1. If we use a likelihood ratio test to compare Models A and 0, we reject the restricted model (i.e. Model 0) at the 1\% significance level (i.e. for a test size---probability of type I error---of 1\%).

1. The pseudo-$R^2$ associated with Model A is equal to 7\%.

1. A model that would perfectly predict the outcome variable (i.e., values of the endogenous variable) would feature of log-likelihood of 0.

1. The receiver operating characteristics (ROC) approach provides an estimate of $\theta$.
   
   
   Use the chi-square quantiles in the statistical appendix or R function `qchisq`.

