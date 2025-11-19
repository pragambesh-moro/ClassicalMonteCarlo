import random
import math
import matplotlib.pyplot as plt

pi_real = math.pi



n_throws_list = [1000, 5000, 10000, 50000, 100000, 500000, 1000000, 5000000, 10000000, 50000000]


results_throws = []  
results_errors = []

print("--- Running Monte Carlo Simulations ---")

for curr_throws in n_throws_list:
    
    hits = 0 
    
    for _ in range(curr_throws):
        x = random.uniform(0, 1)
        y = random.uniform(0, 1)
        if (x**2 + y**2 <= 1):
            hits += 1

    ratio_hits_to_throws = hits / curr_throws
    pi_estimation = 4 * ratio_hits_to_throws
    error = abs(pi_real - pi_estimation) / pi_real * 100


    print(f"Throws: {curr_throws:<10} | Est. Pi: {pi_estimation:.8f} | Error: {error:.5f} %")


    results_throws.append(curr_throws)
    results_errors.append(error)

print("--- Simulation Complete ---")


print("Generating plot...")

plt.figure(figsize=(10, 6))  
plt.plot(results_throws, results_errors, marker='o', linestyle='-')

plt.xscale('log') 
plt.yscale('log') 

plt.title('Monte Carlo Pi Estimation: Error vs. Number of Throws')
plt.xlabel('Number of Throws (Logarithmic Scale)')
plt.ylabel('Percentage Error (Logarithmic Scale)')
plt.grid(True, which="both", ls="--")  

plt.show() 