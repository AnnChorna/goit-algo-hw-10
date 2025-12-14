import math
import random

import matplotlib
import scipy.integrate as spi

matplotlib.use("MacOSX")


def f(x):
    return x ** 2


result, error = spi.quad(f, 0, 2)
print("Integral with scipy f(x) = x^2 [0, 2]: ", result, error, '\n')


def monte_carlo_simulation(a, b, num_experiments):
    average_area = 0

    for _ in range(num_experiments):
        points = [(random.uniform(0, a), random.uniform(0, b)) for _ in range(15000)]
        under_f_points = [point for point in points if point[1] <= f(point[0])]

        M = len(under_f_points)
        N = len(points)
        area = (M / N) * (a * b)

        average_area += area

    average_area /= num_experiments
    return average_area


function_area = monte_carlo_simulation(2, f(2), 100)
print(f"Area of function (100 with experiments):\t {function_area}\t diff: {math.fabs(result - function_area)}")
function_area = monte_carlo_simulation(2, f(2), 200)
print(f"Area of function (200 with experiments):\t {function_area}\t diff: {math.fabs(result - function_area)}")
function_area = monte_carlo_simulation(2, f(2), 1000)
print(f"Area of function (1000 with experiments):\t {function_area}\t diff: {math.fabs(result - function_area)}")
function_area = monte_carlo_simulation(2, f(2), 2000)
print(f"Area of function (2000 with experiments):\t {function_area}\t diff: {math.fabs(result - function_area)}")
function_area = monte_carlo_simulation(2, f(2), 10000)
print(f"Area of function (10000 with experiments):\t {function_area}\t diff: {math.fabs(result - function_area)}")
function_area = monte_carlo_simulation(2, f(2), 20000)
print(f"Area of function (20000 with experiments):\t {function_area}\t diff: {math.fabs(result - function_area)}")
