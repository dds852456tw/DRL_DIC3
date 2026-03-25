import numpy as np
import matplotlib.pyplot as plt

# Bandit setup
true_means = np.array([0.8, 0.7, 0.5])
k = len(true_means)
total_steps = 10000
num_trials = 100  # For performance average

optimal_reward = total_steps * np.max(true_means)

def run_ab_testing(return_details=False):
    rewards = np.zeros(total_steps)
    # Phase 1: Exploration
    # 2000 steps equally divided between A and B
    a_rewards = np.random.binomial(1, true_means[0], 1000)
    b_rewards = np.random.binomial(1, true_means[1], 1000)
    
    rewards[0:1000] = a_rewards
    rewards[1000:2000] = b_rewards
    
    mean_a = np.mean(a_rewards)
    mean_b = np.mean(b_rewards)
    
    best_arm = 0 if mean_a >= mean_b else 1
    
    # Phase 2: Exploitation
    rewards[2000:] = np.random.binomial(1, true_means[best_arm], 8000)
    
    if return_details:
        estimated_means = np.array([mean_a, mean_b, 0.0])
        return rewards, estimated_means
    return rewards

# Other strategies omitted for brevity but I should include them
def run_epsilon_greedy(epsilon=0.1):
    rewards = np.zeros(total_steps)
    q_values = np.zeros(k)
    counts = np.zeros(k)
    for t in range(total_steps):
        if np.random.rand() < epsilon:
            arm = np.random.randint(k)
        else:
            arm = np.argmax(q_values)
        reward = np.random.binomial(1, true_means[arm])
        rewards[t] = reward
        counts[arm] += 1
        q_values[arm] += (reward - q_values[arm]) / counts[arm]
    return rewards

def run_optimistic_initial_values(initial_q=5.0, alpha=0.1):
    rewards = np.zeros(total_steps)
    q_values = np.full(k, initial_q)
    for t in range(total_steps):
        arm = np.argmax(q_values)
        reward = np.random.binomial(1, true_means[arm])
        rewards[t] = reward
        q_values[arm] += alpha * (reward - q_values[arm])
    return rewards

def run_ucb(c=2):
    rewards = np.zeros(total_steps)
    q_values = np.zeros(k)
    counts = np.zeros(k)
    for i in range(k):
        reward = np.random.binomial(1, true_means[i])
        rewards[i] = reward
        counts[i] += 1
        q_values[i] = reward
    for t in range(k, total_steps):
        ucb_values = q_values + c * np.sqrt(np.log(t) / counts)
        arm = np.argmax(ucb_values)
        reward = np.random.binomial(1, true_means[arm])
        rewards[t] = reward
        counts[arm] += 1
        q_values[arm] += (reward - q_values[arm]) / counts[arm]
    return rewards

def run_softmax(tau=0.1):
    rewards = np.zeros(total_steps)
    q_values = np.zeros(k)
    counts = np.zeros(k)
    for t in range(total_steps):
        exp_q = np.exp(q_values / tau)
        probs = exp_q / np.sum(exp_q)
        arm = np.random.choice(k, p=probs)
        reward = np.random.binomial(1, true_means[arm])
        rewards[t] = reward
        counts[arm] += 1
        q_values[arm] += (reward - q_values[arm]) / counts[arm]
    return rewards

def run_thompson_sampling():
    rewards = np.zeros(total_steps)
    alphas = np.ones(k)
    betas = np.ones(k)
    for t in range(total_steps):
        sampled_theta = np.random.beta(alphas, betas)
        arm = np.argmax(sampled_theta)
        reward = np.random.binomial(1, true_means[arm])
        rewards[t] = reward
        if reward == 1:
            alphas[arm] += 1
        else:
            betas[arm] += 1
    return rewards

# Gather AB testing multiple trials for the specific plot
ab_rewards_all = np.zeros((10, total_steps))
for i in range(10):
    ab_rewards_all[i], last_est = run_ab_testing(return_details=True)

# Generate Plot exactly like User's Image 2
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle('Explore-then-Exploit Bandit Simulation\nExplore: $2,000 | Exploit: $8,000 | Total Budget: $10,000', fontweight='bold')

# Subplot 1: Average Return per Dollar
cum_rewards = np.cumsum(ab_rewards_all, axis=1)
# Create an array of step indices from 1 to total_steps
steps = np.arange(1, total_steps + 1)
avg_run_returns = cum_rewards / steps
mean_avg_return = np.mean(avg_run_returns, axis=0)
std_avg_return = np.std(avg_run_returns, axis=0)

ax1.plot(steps, mean_avg_return, label='Avg Return (10 runs)', color='steelblue', linewidth=2)
ax1.fill_between(steps, mean_avg_return - std_avg_return, mean_avg_return + std_avg_return, alpha=0.2, color='steelblue', label='±1 Std Dev')

# Background colors
ax1.axvspan(0, 2000, facecolor='papayawhip', alpha=0.3, label='Explore Phase ($2,000)')
ax1.axvspan(2000, 10000, facecolor='honeydew', alpha=0.3, label='Exploit Phase ($8,000)')
ax1.axhline(0.8, color='red', linestyle=':', label='Best Bandit True Mean (0.8)', linewidth=1)
ax1.axvline(2000, color='orange', linestyle='--')

ax1.set_xlabel('Dollars Spent (Total Budget)')
ax1.set_ylabel('Average Return per Dollar')
ax1.set_title('Cumulative Average Return vs. Dollars Spent')
ax1.set_xlim(0, 10000)
ax1.grid(True, alpha=0.3)
ax1.legend(fontsize='small')

# Subplot 2: Bar chart
labels = ['Bandit A', 'Bandit B', 'Bandit C']
x = np.arange(len(labels))
width = 0.35

# Plot True Means and Estimated Means
ax2.bar(x - width/2, true_means, width, label='True Mean', color='steelblue', alpha=0.8)
ax2.bar(x + width/2, last_est, width, label='Estimated Mean\n(after $2,000 explore)', color='orange', alpha=0.8)

ax2.set_ylabel('Mean Return')
ax2.set_title('True vs. Estimated Bandit Means\n(After Exploration Phase)')
ax2.set_xticks(x)
ax2.set_xticklabels(labels)
ax2.set_ylim(0, 1.1)
ax2.legend()
ax2.grid(axis='y', alpha=0.3)

for i, v in enumerate(true_means):
    ax2.text(i - width/2, v + 0.02, f'{v:.2f}', ha='center', va='bottom', fontsize=8)
for i, v in enumerate(last_est):
    if i < 2:  # Only A and B explored
        ax2.text(i + width/2, v + 0.02, f'{v:.2f}', ha='center', va='bottom', fontsize=8)
    else:
        ax2.text(i + width/2, v + 0.02, f'0.00', ha='center', va='bottom', fontsize=8)

plt.tight_layout()
plt.savefig('explore_exploit_simulation.png')
print("Saved explore_exploit_simulation.png")

# Run all 6 methods for 100 trials and save regret plot
all_results = {
    'A/B Testing': np.zeros((num_trials, total_steps)),
    'Epsilon-Greedy': np.zeros((num_trials, total_steps)),
    'Optimistic Init': np.zeros((num_trials, total_steps)),
    'UCB': np.zeros((num_trials, total_steps)),
    'Softmax': np.zeros((num_trials, total_steps)),
    'Thompson Sampling': np.zeros((num_trials, total_steps))
}

for i in range(num_trials):
    all_results['A/B Testing'][i] = run_ab_testing()
    all_results['Epsilon-Greedy'][i] = run_epsilon_greedy()
    all_results['Optimistic Init'][i] = run_optimistic_initial_values()
    all_results['UCB'][i] = run_ucb(c=0.5)
    all_results['Softmax'][i] = run_softmax()
    all_results['Thompson Sampling'][i] = run_thompson_sampling()

plt.figure(figsize=(10, 6))
for name, res in all_results.items():
    mean_cum_rewards = np.mean(np.cumsum(res, axis=1), axis=0)
    optimal_cum_rewards = np.arange(1, total_steps + 1) * np.max(true_means)
    plt.plot(optimal_cum_rewards - mean_cum_rewards, label=name)

plt.xlabel('Steps')
plt.ylabel('Cumulative Regret')
plt.title('Performance Comparison of 6 Bandit Strategies (Regret vs Time)')
plt.legend()
plt.grid(True)
plt.savefig('performance_plot.png')
print("Saved performance_plot.png")
