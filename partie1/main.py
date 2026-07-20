import matplotlib.pyplot as plt
import numpy as np
import matplotlib.animation as animation
from poisson import Poisson


num_poissons = 150
dt = 0.1
longueur_fleche = 0.08

poissons = [Poisson() for _ in range(num_poissons)]

fig = plt.figure()
ax = fig.add_subplot(projection="3d")

ax.set_title("Partie 1 - Mouvement aléatoire ")
ax.set(xlim3d=(0, 1), xlabel="X")
ax.set(ylim3d=(0, 1), ylabel="Y")
ax.set(zlim3d=(0, 1), zlabel="Z")

positions = np.array([poisson.position for poisson in poissons])
vitesses = np.array([poisson.vitesse for poisson in poissons])

normes = np.linalg.norm(vitesses, axis=1, keepdims=True)
normes[normes == 0] = 1
directions = vitesses / normes

quiver = ax.quiver(
    positions[:, 0],
    positions[:, 1],
    positions[:, 2],
    directions[:, 0],
    directions[:, 1],
    directions[:, 2],
    length=longueur_fleche,
    normalize=True,
    color="pink"
)


def update(frame):
    global quiver

    for poisson in poissons:
        poisson.update(dt=dt)

    positions = np.array([poisson.position for poisson in poissons])
    vitesses = np.array([poisson.vitesse for poisson in poissons])

    normes = np.linalg.norm(vitesses, axis=1, keepdims=True)
    normes[normes == 0] = 1
    directions = vitesses / normes

    quiver.remove()

    quiver = ax.quiver(
        positions[:, 0],
        positions[:, 1],
        positions[:, 2],
        directions[:, 0],
        directions[:, 1],
        directions[:, 2],
        length=longueur_fleche,
        normalize=True,
        color="pink"
    )

    return quiver,


ani = animation.FuncAnimation(
    fig,
    update,
    frames=200,
    interval=100,
    blit=False
)

plt.show()