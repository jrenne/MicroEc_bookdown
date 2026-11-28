---
id: "micro-estimation-2022-q2"
title: "Likelihood restrictions and model comparison"
difficulty: "Standard"
type: "True/false with justification"
related: "TestMLE"
source_exam: "MicroEc_2022Exam/Rcodes2022_OLD/Questions/Q2.Rnw"
---

## Statement
For each assertion, decide whether it is true or false and justify your answer.

We estimate a binary logit model involving 6 explanatory variables (including a constant, $\theta_1$). Estimated parameters are gathered in vector $\theta$. We obtain a maximum log-likelihood of  $-300$. This model is called Model A.

We subsequently estimate the same model under the following two restrictions: $\theta_3=0$ and $\theta_1=4\theta_5$. We then obtain a (constrained) maximum value of the log-likelihood of $-303$. This restricted model is called Model B.

Finally, we estimate a model containing only a constant, and we obtain a maximum log-likelihood of -500. This model is called Model 0.



1. If we use a likelihood ratio test to compare Models A and B, we reject the restricted model (i.e. Model B) at the 1\% significance level (i.e. for a test size---probability of type I error---of 1\%).

1. If we use a likelihood ratio test to compare Models A and 0, we reject the restricted model (i.e. Model 0) at the 1\% significance level (i.e. for a test size---probability of type I error---of 1\%).

1. The pseudo-$R^2$ associated with Model A is equal to 40\%.

1. Assume that Model A is correctly specified. If the sample length is large, then the distributions of the estimated parameters (for Model A) can be approximated by $\chi^2$ distributions.

1. The receiver operating characteristics (ROC) curve could be used to assess the ability of the model to predict outcomes (i.e. values of the endogenous variable).
   
   
   Use the chi-square quantiles in the statistical appendix or R function `qchisq`.

