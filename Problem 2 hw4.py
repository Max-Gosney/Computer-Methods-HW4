import numpy as np
from scipy.optimize import fsolve
import matplotlib.pyplot as plt

def getInputs():
    x1 = input("Circle center x1? (1) ").strip()
    y1 = input("Circle center y1? (0) ").strip()
    R  = input("Circle radius? (4) ").strip()
    a  = input("Parabola width a? (0.5) ").strip()
    b  = input("Parabola offset b? (1.0) ").strip()

    x1 = 1 if x1 == "" else float(x1)
    y1 = 0 if y1 == "" else float(y1)
    R  = 4 if R == "" else float(R)
    a  = 0.5 if a == "" else float(a)
    b  = 1.0 if b == "" else float(b)

    return x1, y1, R, a, b

def system(vars, x1, y1, R, a, b):
    x, y = vars
    eq1 = (y - y1)**2 + (x - x1)**2 - R**2
    eq2 = y - (a*x**2 + b)

    return [eq1, eq2]

def main():
    x1, y1, R, a, b = getInputs()
    guesses = [
        (-3, 3),
        (3, 3),
        (-3, -3),
        (3, -3)
    ]
    solutions = []

    for guess in guesses:
        sol = fsolve(system, guess, args=(x1, y1, R, a, b))
        sol = np.round(sol, 5)
        if not any(np.allclose(sol, s) for s in solutions):
            solutions.append(sol)

    print("\nIntersection Points:")
    for sol in solutions:
        print(f"x = {sol[0]:.5f}, y = {sol[1]:.5f}")


    x_vals = np.linspace(-10, 10, 400)
    y_parabola = a*x_vals**2 + b

    theta = np.linspace(0, 2*np.pi, 400)
    x_circle = x1 + R*np.cos(theta)
    y_circle = y1 + R*np.sin(theta)

    plt.figure()
    plt.plot(x_vals, y_parabola)
    plt.plot(x_circle, y_circle)

    for sol in solutions:
        plt.scatter(sol[0], sol[1])

    plt.xlim(-10, 10)
    plt.ylim(-10, 10)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Circle and Parabola Intersection")
    plt.grid()
    plt.show()


if __name__ == "__main__":
    main()