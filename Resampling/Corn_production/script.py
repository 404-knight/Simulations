""" Modelling Corn Production """
import numpy as np
np.random.seed(223)

# Initialize variables
cost = 5000
rain = np.random.normal(50, 15) #mu and std respectively.
# Corn Production Model
def corn_produced(rain, cost):
    mean_corn = 100*(((cost)**(0.1))*((rain)**(0.2)))
    corn = np.random.poisson(mean_corn)
    return corn

# Simulate and print corn production
corn_result = corn_produced(rain, cost)
print("Simulated Corn Production = {}".format(corn_result))
