import matplotlib.pyplot as plt
def dichotomy_method(func, a, b, error_accepted):

    def f(x):
        return eval(func, {"x": x})

    if f(a) * f(b) >= 0:
        print("there's no root for this function ")
        return None

    error = abs(b - a)
    iterations = 0
    midpoints = []
    while error > error_accepted:
        c = (a + b) / 2
        midpoints.append(c)

        if f(a) * f(c) < 0:
            b = c
        else:
            a = c

        error = abs(b - a)
        iterations += 1

    print(f"root ≈ {(a+b)/2}")
    print(f"iterations = {iterations}")
    print(f"final error= {error}")
    print(f"the lower boundry  a= {a}, and the upper one  b= {b}")

    root=(a + b) / 2

    step = 0.01
    x_vals = [a - 1 + i * step for i in range(int((b - a + 2) / step))]
    y_vals = [f(x) for x in x_vals]

    plt.plot(x_vals, y_vals, label=func)
    plt.axhline(0, color="black", linestyle="--")
    plt.scatter(midpoints, [f(c) for c in midpoints], color="blue", label="midpoints") 

    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.title("dichotomy method")
    plt.legend()
    plt.show()

    return root
#just a try 
dichotomy_method("x**2 - 2", 1, 2, 1e-6)






