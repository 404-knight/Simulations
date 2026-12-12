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

3. Permutation testing - involves switching the labels in a dataset.
