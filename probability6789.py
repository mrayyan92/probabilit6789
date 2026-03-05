import numpy as np
import math

lambda_val = 10

def poisson_pmf(k, lam):
    return (lam**k * np.exp(-lam)) / math.factorial(k)

k_values_12_plus = np.arange(12, 31)
prob_12_or_more = sum(poisson_pmf(k, lambda_val) for k in k_values_12_plus)

k_values_12_18 = np.arange(12, 19)
prob_12_to_18 = sum(poisson_pmf(k, lambda_val) for k in k_values_12_18)

print(f"P(X >= 12): {prob_12_or_more:.6f}")
print(f"P(12 <= X <= 18): {prob_12_to_18:.6f}")