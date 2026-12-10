import numpy as np

np.random.seed(123)

# Initialize success, sims and urn
success, sims = 0, 5000
urn = ['w']*7 + ['b']*6

for _ in range(sims):
	# Draw 4 balls without replacement
	draw = np.random.choice(urn, replace = False, size = 4)
	# Count the number of successes.
	if ((draw[0] == 'w') & (draw[2] == 'w')) & ((draw[1] == 'b') & (draw[3] == 'b')):
		success += 1
		
print("Probability of success = {}".format(success/sims))
