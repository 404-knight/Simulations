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
