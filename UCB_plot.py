import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Load the UCB results CSV file
data = pd.read_csv('ucb_results.csv')

# Plot Latency vs. Temperature
plt.figure(figsize=(10, 6))
plt.plot(data['Trial'], data['Latency(ms)'], label='Latency (ms)')
plt.plot(data['Trial'], data['Temperature(°C)'], label='Temperature (°C)')
plt.xlabel('Trial')
plt.ylabel('Latency / Temperature')
plt.title('Latency and Temperature Over Trials')
plt.legend()
plt.savefig('latency_vs_temperature.pdf')  
plt.close()  # Close the figure to avoid display issues

# Plot Reward Over Trials
plt.figure(figsize=(10, 6))
plt.plot(data['Trial'], data['Reward'], label='Reward')
plt.xlabel('Trial')
plt.ylabel('Reward')
plt.title('Reward Over Trials')
plt.legend()
plt.savefig('reward_over_trials.pdf')  # Save image as PNG
plt.close()

# 3D Scatter Plot of Latency, Temperature, and Reward
fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(data['Latency(ms)'], data['Temperature(°C)'], data['Reward'], c='r', marker='o')
ax.set_xlabel('Latency (ms)')
ax.set_ylabel('Temperature (°C)')
ax.set_zlabel('Reward')
plt.title('3D Plot: Latency vs. Temperature vs. Reward')
plt.savefig('3d_latency_temp_reward.pdf')  
plt.close()
