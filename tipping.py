import numpy as np
import matplotlib.pyplot as plt
import scipy
from scipy.stats import norm
from fitting_functions import *

data = np.loadtxt('tips.csv', delimiter=',', dtype=str)

x = data[1:, 0].astype(np.float32)
y = data[1:, 1].astype(np.float32)

params, params_cov = scipy.optimize.curve_fit(linear, x, y)
slope = params[0]
intercept = params[1]

y_units = '%'
x_units = 'dollars'

print_equation(slope, intercept, y_units, x_units)

fig = plt.figure()
plt.scatter(x, y, label='data')
plt.plot(x, linear(x, slope, intercept), label = 'Linear fit')
plt.legend(loc='best')
plt.xlabel("bill (dollars)")
plt.ylabel("percent tip(%)")
plt.show()
