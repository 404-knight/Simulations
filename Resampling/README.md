### Resampling
- Resampling refers to the application of resampling methods to create new data sets out of existing ones.

### Resampling methods
1. Bootstrap resampling - a dataset is sampled repeatedly without replacement.
 
 - The name bootstrapping refers to the fact that we use an existing dataset to simulate multiple different datasets.

 - Some bootstrapped statistics, especially those concerning dispersion of the data like standard deviation tend to be inherently biased.Balanced bootstrap may help correct this bias.

 - Keep in mind that the reliability of the bootstrap is dependent on the original sample being a reasonable representation of the population.

2. Jackknife resampling - similar to bootstrapping, except that there is no random sampling.
   - Instead, one or more observations from the original dataset are systematically excluding in creating new datasets.
   - Useful in estimating the bias and variance of estimators.
   - Seen as linear approximations of bootstrapping.

- Developed by John Turkey and saw this procedure as a quick tool that could be applied to a variety of problems.
- It is particularly useful when the underlying distribution of the data is unknown.

- Just like bootstrapping, you create multiple samples from the original dataset and calculate your statistic for each of the samples. What differs is how these samples are created.

3. Permutation testing - involves switching the labels in a dataset.

- Permutation tries to obtain the distribution of the test statistic under te null without making any strong assumptions about the data as opposed to classical tests like the t-test and ch-squared test which rely on probability distributions.

#### Steps involved;
 
 - A permutation test is a kind of non-parametric test, which only assumes that it is possible for all treatment groups to be very similar. 
 - Consider data from two groups A and B. A permutation basically involves the following steps.
 1. First we determine the test statistic, usually the difference in means of the two groups
 2. The observations are pooled and a new dataset is generated for every possible permutation of labels in groups A and B. In practice, it gets restrictive to llok at every single permutation, so we use a random sample of the possible permutations.
 3. Calculate the difference in means of these datasets. This set of calculated differences is the exact distribution of te difference in means under the null hypothesis where the group labels are irrelevant
 4. As a final step, we can check to see where our statistic falls in this distribution. For instance, if the statistic falls within the 95% confidence interval, we can say that there's no real difference between groups A and B

 ### Power(Statistical Power)

 - Power is defined as the probability of correctly rejecting the null hypothesis given a true alternative hypothesis.
 - Think of it as the ability of the test or experiment to detect an effect or difference between treatment and control if it really exists.
 - Power depends on the sample size, significance level alpha and the effect size. Typically, 80% power is recommended as  good statistical hygiene.
 - A power analysis is prformed before running an experiment and is typically used to determine the sample size needed to detect our hypothesized effect size.
 - Once we know our data generating process, this task can be easily achieved using simulation.

 Example: Suppose you find that the time users spend on your website is normally distributed and you simulate time spent by control users. You can then simulate time spent by treatment users by increasing the mean by the effect size, say 10%. The number of samples in both cases is initially fixed at a small number, say 50. Now just run a t-test or a permutation test from our earlier lesson, and get a p-value. Repeat this process a number of times and calculate the fraction of times this p-value was less than 0.05. This is your power. If power is less than 80%, increase the sample size and rerun the process. If it is greater than or equal to 80%, stop. You've found a sample size that gives you 80% power to detect a 10% change at a significance level of 0.05. 


