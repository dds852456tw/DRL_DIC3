import numpy as np
import matplotlib.pyplot as plt

# Simulate A/B/C Test where each gets pulled 3333 times independently
true_means = [0.8, 0.7, 0.5]
pulls = 3334

fig, ax = plt.subplots(figsize=(10, 6))

for i, (name, p) in enumerate(zip(['Bandit A', 'Bandit B', 'Bandit C'], true_means)):
    rewards = np.random.binomial(1, p, pulls)
    cum_rewards = np.cumsum(rewards)
    mean_rewards = cum_rewards / np.arange(1, pulls + 1)
    
    # Matching the colors in the user's image (blue, orange, green)
    if i == 0: color = "tab:blue"
    elif i == 1: color = "tab:orange"
    else: color = "tab:green"
    
    ax.plot(np.arange(1, pulls + 1), mean_rewards, label=name, color=color)

ax.set_title('A/B Test Simulation: Average Return vs Dollars Spent')
ax.set_xlabel('Dollars Spent per Bandit')
ax.set_ylabel('Average Return')
ax.set_ylim(0.43, 0.83) # Match original image Y-axis
ax.grid(True)
ax.legend(loc='lower right')

plt.tight_layout()
plt.savefig('ab_test_simulation_plot.png', dpi=100)
print("Saved ab_test_simulation_plot.png")
