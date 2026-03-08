import numpy as np
import math
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D

X_SCALE = 0.2
BUFFER_SIZE = 400


def compute_complex_exp(x, n=40):
    sum_re = 0
    sum_im = 0

    for i in range(n):
        term = x**i / math.factorial(i)

        if i % 4 == 0:
            sum_re += term
        elif i % 4 == 1:
            sum_im += term
        elif i % 4 == 2:
            sum_re -= term
        else:
            sum_im -= term

    return sum_re, sum_im


x_values = np.linspace(0, 10, BUFFER_SIZE)

re_vals = []
im_vals = []













for x in x_values:
    re, im = compute_complex_exp(x)
    re_vals.append(re)
    im_vals.append(im)

re_vals = np.array(re_vals)
im_vals = np.array(im_vals)
z_vals = x_values * X_SCALE
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

line, = ax.plot([], [], [], lw=2)

ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.set_zlim(0, max(z_vals))

ax.set_xlabel("Re")
ax.set_ylabel("Im")
ax.set_zlabel("x")

def update(frame):
    line.set_data(re_vals[:frame], im_vals[:frame])
    line.set_3d_properties(z_vals[:frame])
    return line,

ani = FuncAnimation(fig, update, frames=BUFFER_SIZE, interval=20)

plt.show()

