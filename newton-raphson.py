import math
import matplotlib.pyplot as plt

def f(x):
    return x**2 - 2

def df(x):
    return 2 * x

def newton_raphson(x0, eps, max_iter=100):
    iterations = 0
    x = x0
    history = [x]

    while iterations < max_iter:
        x_next = x - f(x) / df(x)
        history.append(x_next)
        iterations += 1

        if abs(x_next - x) < eps:
            return x_next, iterations, history

        x = x_next

    print("theres a problem it doesn't converge ")
    return x, iterations, history

eps = 1e-6
x0 = 1
root, iterations, history = newton_raphson(x0, eps)

print("root=", root)
print("iterations =", iterations)

x_vals = [i / 10 for i in range(0, 30)]
y_vals = [f(x) for x in x_vals]

plt.axhline(0)
plt.plot(x_vals, y_vals, label="f(x) = x² - 2")

y_history = [f(x) for x in history]

plt.scatter(history, y_history, color="red", label="Newton iterations")
plt.plot(history, y_history, linestyle="dashed", color="gray")

plt.title("Newton-Raphson Method")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend()
plt.show()


