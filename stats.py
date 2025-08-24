import pandas as pd
import statistics as stats
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
data_list = np.random.randint(1,101,500)
data = np.array(data_list)

mean = np.mean(data)
variance = data.var(ddof=1) #n-1
standard_deviation = data.std(ddof=1)

print(mean)
hypothesized_popmean = 60

z_score = (mean - hypothesized_popmean) / standard_deviation

print(z_score)

confidence_level = 0.95
z_statistic = 1.960
standard_error = standard_deviation / np.sqrt(data.size)
margin_of_error = z_statistic * standard_error

confidence_interval_upper = mean + margin_of_error
confidence_interval_lower = mean - margin_of_error

print(mean, confidence_interval_upper, confidence_interval_lower)

# H0 (null) - the true population mean is 50
# Ha (alternative) - the true population is not 50 
degrees_of_freedom = data.size - 1
hypothesized_mean = 44
t_statistic = (mean - hypothesized_mean) / standard_error
print(t_statistic)
p_value = 0.0001

if p_value <= 0.05:
    print("Reject the null hypothesis")
else :
    print("Do not reject the null hypothesis")





