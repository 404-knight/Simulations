import numpy as np

np.random.seed(111)

# Pre-set constant variables
deck, sims, coincidences = np.arange(1, 14), 10000, 0

for _ in range(sims):
	# Draw all the cards without replacement to simulate one game.
	draw = np.random.choice(deck, size=len(deck), replace=False)
	# check if there are any coincidences
	coincidence = (draw == list(np.arange(1, 14))).any()
	if coincidence == True:
		coincidences += 1
		
# calculate probability of winning
prob_of_winning = 1-coincidences/sims
print("probability of winning = {}".format(prob_of_winning))
