## Statistical Simulation in Python

- Simply put, a simulation involves repeated random sampling.

Topics covered
* Basics of randomness and simulation.
* Simulation and probability.
* Bootstrapping and resampling methods.
* Advanced applications of simulation.

### Random Variables

#### Continuous and Discrete random varibles.
- A continous random variable has an infinite number of outcomes. A discrete random variable has a fixed number of outcomes. 
- Height and number of outcomes in a dice roll are examples of both variables respectively.

### Probability Distributions.

#### Continous Probability Distributions vs Discrete Probability Distributions.

- Likelihood of observing an outcome given a set of all possible outcomes.
- In continuous probability distribution, the distribution is represented by a probability density function and the probability defined over an interval eg normal distribution.

- In discrete probability distribution the probability is represented by Probability Mass Function. Examples include Binomial and Poisson Distribution(typically used for modelling the average rate at which events occur.)

### Simulation Steps
1.Define possible outcomes for random variables.
2. Assign probabilities.
3. Define relationships between random variables.
4. Get multiple outcomes by repeated random sampling.
5. Analyze sample outcomes.

## Probability Basics

#### 1. Sample Space
 - A sample space is a set of all possible outcomes
 
#### 2. Probability
 - Given a sample space, probability is a number that helps us understand the likelihood of occurrence of an event within that sample space.
 
#### 3. Mutually exclusive events.
 - Two events, A and B, are mutually exclusive if they cannot occur at the same time, implying that the probability of them occuring jointly is zero.
 - In general, the probability of two events A and B is the probability of A plus the probability of B minus the probability of A & B occuring together.
 
 - Simulations are very helpful in arriving at estimates of probability.
 - Estimating probability typically involves a simple five step process:
 
     1. Construct a sample space for events which has all possible outcomes.
     2. Determine how to simulate one random outcome.
     3. Determine rule for success - this could involve a combination of events.
     4. Sample repeatedly and count successes.
     5. Calculate the frequency of success as an estimate of probability.
     
     
     
### More Probability Concepts.

#### 1. Conditional Probability
 - The conditional probability of an event A given event B is defined as the probability of A occuring given that B has already occurred.
 - It's calculated as the probability of A intersection B divided by the probability of B.
 - The probability of B given A is the probability of B intersection A divided by the probability of A.
 - In both cases, notice that the numerators are identical.
 - If we assume that neither P(A) nor P(B) is zero, then we can easily derive the Bayes' rule.
 
 #### 2. Bayes Rule
 - Helps understand the probability of an event using prior knowledge about factors that might have influenced that event.
 
 * Conditional Probability
    - P(A|B) = P(A $$A \cap B$$)/P(B)
    
  * Bayes' Rule:
  
    - P(A|B) = (P(B|A)P(A))/P(B)
    
#### 2. Independent Events.
    - Independent events are events where the probability of one occurring is independent of the  probability of the other.
    - Mathematically, this is expressed as the probability of A intersection B equals the product of the marginal probabilities of A and B

    
#### Python - random.seed() method ;;; numpy.random.seed() method

- This method is used to initialie the random number generator so that it produces the same sequence of random numbers every time  a program is run.

- Fixing a fixed seed value, randomness becomes reproducible, which is essential for debugging, testing and scientific experiments.

* Ensures consistent results across multiple executions.
* Helps in debugging and verifying program output.
* Supports reproducible experiments in machine leraning and simulations.
* Useful for controlled randomness in game development and testing.

- [For more information and examples](https://www.geeksforgeeks.org/python/random-seed-in-python/)
