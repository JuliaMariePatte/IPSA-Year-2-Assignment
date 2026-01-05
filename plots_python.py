import numpy as np
import matplotlib.pyplot as plt

#%% TASK 1

safety_factor = 1.20

# Data
data = np.loadtxt("times_task1.txt")

# Statistics
mean = np.mean(data)
median = np.median(data)
q1 = np.percentile(data, 25)
q3 = np.percentile(data, 75)
min_val = np.min(data)
max_val = np.max(data)
wcet = max_val * safety_factor

# Deadline = 80% of WCET without safety margin
wcet_no_margin = max_val
deadline = 0.8 * wcet_no_margin

# Probability of missing the deadline
deadline_miss_prob = np.sum(data > deadline) / len(data)

# Values
print("Task 1 :")
print(f"Mean     : {mean:.6f} s")
print(f"Median   : {median:.6f} s")
print(f"Q1 (25%) : {q1:.6f} s")
print(f"Q3 (75%) : {q3:.6f} s")
print(f"Min      : {min_val:.6f} s")
print(f"Max      : {max_val:.6f} s")
print(f"WCET     : {wcet:.6f} s")
print(f"Deadline (80% WCET, no safety) : {deadline:.6f} s")
print(f"Probability of deadline miss   : {deadline_miss_prob*100:.6f} %")

# Plots
plt.figure(figsize=(12, 6))
plt.hist(data, bins=200, density=True, edgecolor='black', alpha=0.7, label='Distribution')
plt.axvline(mean, color='red', linestyle='--', linewidth=2, label=f'Mean: {mean:.6f}')
plt.axvline(median, color='green', linestyle='--', linewidth=2, label=f'Median: {median:.6f}')
plt.axvline(min_val, color='blue', linestyle=':', linewidth=2, label=f'Min: {min_val:.6f}')
plt.axvline(max_val, color='orange', linestyle=':', linewidth=2, label=f'Max: {max_val:.6f}')
plt.axvline(wcet, color='magenta', linestyle=':', linewidth=2, label=f'WCET: {wcet:.6f}')
plt.axvline(deadline, color='purple', linestyle='-.', linewidth=2,label=f'Deadline: {deadline:.6f}')

plt.xlabel("Execution time (s)")
plt.ylabel("Density")
plt.title("Distribution - Task 1")
plt.legend(loc='best')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

#%% TASK 2

# Data
data = np.loadtxt("times_task2.txt")

# Statistics
mean = np.mean(data)
median = np.median(data)
q1 = np.percentile(data, 25)
q3 = np.percentile(data, 75)
min_val = np.min(data)
max_val = np.max(data)
wcet = max_val * safety_factor

# Deadline = 80% of WCET without safety margin
wcet_no_margin = max_val
deadline = 0.8 * wcet_no_margin

# Probability of missing the deadline
deadline_miss_prob = np.sum(data > deadline) / len(data)

# Values
print("Task 2 :")
print(f"Mean     : {mean:.6f} s")
print(f"Median   : {median:.6f} s")
print(f"Q1 (25%) : {q1:.6f} s")
print(f"Q3 (75%) : {q3:.6f} s")
print(f"Min      : {min_val:.6f} s")
print(f"Max      : {max_val:.6f} s")
print(f"WCET     : {wcet:.6f} s")
print(f"Deadline (80% WCET, no safety) : {deadline:.6f} s")
print(f"Probability of deadline miss   : {deadline_miss_prob*100:.6f} %")

# Plots
plt.figure(figsize=(12, 6))
plt.hist(data, bins=200, density=True, edgecolor='black', alpha=0.7, label='Distribution')
plt.axvline(mean, color='red', linestyle='--', linewidth=2, label=f'Mean: {mean:.6f}')
plt.axvline(median, color='green', linestyle='--', linewidth=2, label=f'Median: {median:.6f}')
plt.axvline(min_val, color='blue', linestyle=':', linewidth=2, label=f'Min: {min_val:.6f}')
plt.axvline(max_val, color='orange', linestyle=':', linewidth=2, label=f'Max: {max_val:.6f}')
plt.axvline(wcet, color='magenta', linestyle=':', linewidth=2, label=f'WCET: {wcet:.6f}')
plt.axvline(deadline, color='purple', linestyle='-.', linewidth=2,label=f'Deadline: {deadline:.6f}')

plt.xlabel("Execution time (s)")
plt.ylabel("Density")
plt.title("Distribution - Task 2")
plt.legend(loc='best')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

#%% TASK 3

# Data
data = np.loadtxt("times_task3.txt")

# Statistics
mean = np.mean(data)
median = np.median(data)
q1 = np.percentile(data, 25)
q3 = np.percentile(data, 75)
min_val = np.min(data)
max_val = np.max(data)
wcet = max_val * safety_factor

# Deadline = 80% of WCET without safety margin
wcet_no_margin = max_val
deadline = 0.8 * wcet_no_margin

# Probability of missing the deadline
deadline_miss_prob = np.sum(data > deadline) / len(data)

# Values
print("Task 3 :")
print(f"Mean     : {mean:.6f} s")
print(f"Median   : {median:.6f} s")
print(f"Q1 (25%) : {q1:.6f} s")
print(f"Q3 (75%) : {q3:.6f} s")
print(f"Min      : {min_val:.6f} s")
print(f"Max      : {max_val:.6f} s")
print(f"WCET     : {wcet:.6f} s")
print(f"Deadline (80% WCET, no safety) : {deadline:.6f} s")
print(f"Probability of deadline miss   : {deadline_miss_prob*100:.6f} %")

# Plots
plt.figure(figsize=(12, 6))
plt.hist(data, bins=200, density=True, edgecolor='black', alpha=0.7, label='Distribution')
plt.axvline(mean, color='red', linestyle='--', linewidth=2, label=f'Mean: {mean:.6f}')
plt.axvline(median, color='green', linestyle='--', linewidth=2, label=f'Median: {median:.6f}')
plt.axvline(min_val, color='blue', linestyle=':', linewidth=2, label=f'Min: {min_val:.6f}')
plt.axvline(max_val, color='orange', linestyle=':', linewidth=2, label=f'Max: {max_val:.6f}')
plt.axvline(wcet, color='magenta', linestyle=':', linewidth=2, label=f'WCET: {wcet:.6f}')
plt.axvline(deadline, color='purple', linestyle='-.', linewidth=2,label=f'Deadline: {deadline:.6f}')

plt.xlabel("Execution time (s)")
plt.ylabel("Density")
plt.title("Distribution - Task 3")
plt.legend(loc='best')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

#%% TASK 4

# Data
data = np.loadtxt("times_task4.txt")

# Statistics
mean = np.mean(data)
median = np.median(data)
q1 = np.percentile(data, 25)
q3 = np.percentile(data, 75)
min_val = np.min(data)
max_val = np.max(data)
wcet = max_val * safety_factor

# Deadline = 80% of WCET without safety margin
wcet_no_margin = max_val
deadline = 0.8 * wcet_no_margin

# Probability of missing the deadline
deadline_miss_prob = np.sum(data > deadline) / len(data)

# Values
print("Task 4 :")
print(f"Mean     : {mean:.6f} s")
print(f"Median   : {median:.6f} s")
print(f"Q1 (25%) : {q1:.6f} s")
print(f"Q3 (75%) : {q3:.6f} s")
print(f"Min      : {min_val:.6f} s")
print(f"Max      : {max_val:.6f} s")
print(f"WCET     : {wcet:.6f} s")
print(f"Deadline (80% WCET, no safety) : {deadline:.6f} s")
print(f"Probability of deadline miss   : {deadline_miss_prob*100:.6f} %")

# Plots
plt.figure(figsize=(12, 6))
plt.hist(data, bins=200, density=True, edgecolor='black', alpha=0.7, label='Distribution')
plt.axvline(mean, color='red', linestyle='--', linewidth=2, label=f'Mean: {mean:.6f}')
plt.axvline(median, color='green', linestyle='--', linewidth=2, label=f'Median: {median:.6f}')
plt.axvline(min_val, color='blue', linestyle=':', linewidth=2, label=f'Min: {min_val:.6f}')
plt.axvline(max_val, color='orange', linestyle=':', linewidth=2, label=f'Max: {max_val:.6f}')
plt.axvline(wcet, color='magenta', linestyle=':', linewidth=2, label=f'WCET: {wcet:.6f}')
plt.axvline(deadline, color='purple', linestyle='-.', linewidth=2,label=f'Deadline: {deadline:.6f}')

plt.xlabel("Execution time (s)")
plt.ylabel("Density")
plt.title("Distribution - Task 4")
plt.legend(loc='best')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

#%% TASK 5

# Data
data = np.loadtxt("times_task5.txt")

# Statistics
mean = np.mean(data)
median = np.median(data)
q1 = np.percentile(data, 25)
q3 = np.percentile(data, 75)
min_val = np.min(data)
max_val = np.max(data)
wcet = max_val * safety_factor

# Deadline = 80% of WCET without safety margin
wcet_no_margin = max_val
deadline = 0.8 * wcet_no_margin

# Probability of missing the deadline
deadline_miss_prob = np.sum(data > deadline) / len(data)

# Values
print("Task 5 :")
print(f"Mean     : {mean:.6f} s")
print(f"Median   : {median:.6f} s")
print(f"Q1 (25%) : {q1:.6f} s")
print(f"Q3 (75%) : {q3:.6f} s")
print(f"Min      : {min_val:.6f} s")
print(f"Max      : {max_val:.6f} s")
print(f"WCET     : {wcet:.6f} s")
print(f"Deadline (80% WCET, no safety) : {deadline:.6f} s")
print(f"Probability of deadline miss   : {deadline_miss_prob*100:.6f} %")

# Plots
plt.figure(figsize=(12, 6))
plt.hist(data, bins=200, density=True, edgecolor='black', alpha=0.7, label='Distribution')
plt.axvline(mean, color='red', linestyle='--', linewidth=2, label=f'Mean: {mean:.6f}')
plt.axvline(median, color='green', linestyle='--', linewidth=2, label=f'Median: {median:.6f}')
plt.axvline(min_val, color='blue', linestyle=':', linewidth=2, label=f'Min: {min_val:.6f}')
plt.axvline(max_val, color='orange', linestyle=':', linewidth=2, label=f'Max: {max_val:.6f}')
plt.axvline(wcet, color='magenta', linestyle=':', linewidth=2, label=f'WCET: {wcet:.6f}')
plt.axvline(deadline, color='purple', linestyle='-.', linewidth=2,label=f'Deadline: {deadline:.6f}')

plt.xlabel("Execution time (s)")
plt.ylabel("Density")
plt.title("Distribution - Task 5")
plt.legend(loc='best')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
