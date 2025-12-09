import matplotlib.pyplot as plt
# as we can't use numpy library so we cant call the devivation function so we will implement this algorthim with an exemple 
def f(x):
    return x**2 - 2

def g(x):
    return 0.5 * (x + 2/x)  

def fixed_point(x0, eps=1e-6, max_iter=100):
    x = x0
    history = [x]
    for _ in range(max_iter):
        x_next = g(x)
        history.append(x_next)
        if abs(x_next - x) < eps:
            break
        x = x_next
    return x_next, len(history)-1, history

root, iterations, history = fixed_point(1)

print("root =", root)
print("iterations =", iterations)

x_vals = [i/10 for i in range(0, 30)]
plt.plot(x_vals, [f(x) for x in x_vals], label="f(x)")
plt.scatter(history, [f(x) for x in history], color="green", label="Iterates")
plt.axhline(0, color="black")
plt.legend()
plt.show()
plt.title("fixed point method")

