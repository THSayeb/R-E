from scipy.stats import binom

n = 30
p = 10 / 30

prob_12_or_more = binom.sf(11, n, p)
prob_12_to_18 = binom.cdf(18, n, p) - binom.cdf(11, n, p)

print(f"Probability of 12 or more days of rain: {prob_12_or_more:.4f}")
print(f"Probability of observing between 12 and 18 days of rain: {prob_12_to_18:.4f}")
