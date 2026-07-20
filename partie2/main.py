import matplotlib.pyplot as plt
import numpy as np
import matplotlib.animation as animation
import random
from poisson import Poisson


num_poissons = 150
dt = 0.1
longueur_fleche = 0.08

rayon_contamination = 0.18
periode_propagation = 8
intensite_variation = 0.03

poissons = [Poisson() for _ in range(num_poissons)]

leader_index = random.randint(0, num_poissons - 1)
leader = poissons[leader_index]
leader.leader = True
leader.contamine = True

variation_leader = np.array([0.08, 0.02, 0.04])
leader.vitesse += variation_leader

fig = plt.figure()
ax = fig.add_subplot(projection="3d")

ax.set_title("Partie 2 - Effet Trafalgar")
ax.set(xlim3d=(0, 1), xlabel="X")
ax.set(ylim3d=(0, 1), ylabel="Y")
ax.set(zlim3d=(0, 1), zlabel="Z")


def get_positions_vitesses_couleurs():
    positions = np.array([poisson.position for poisson in poissons])
    vitesses = np.array([poisson.vitesse for poisson in poissons])

    normes = np.linalg.norm(vitesses, axis=1, keepdims=True)
    normes[normes == 0] = 1
    directions = vitesses / normes

    couleurs = []

    for poisson in poissons:
        if poisson.leader:
            couleurs.append("red")
        elif poisson.contamine:
            couleurs.append("green")
        else:
            couleurs.append("pink")

    return positions, directions, couleurs


positions, directions, couleurs = get_positions_vitesses_couleurs()

quiver = ax.quiver(
    positions[:, 0],
    positions[:, 1],
    positions[:, 2],
    directions[:, 0],
    directions[:, 1],
    directions[:, 2],
    length=longueur_fleche,
    normalize=True,
    colors=couleurs
)


def distance(p1, p2):
    return np.linalg.norm(p1 - p2)


def propager_trafalgar():
    nouveaux_contamines = []

    for i, poisson in enumerate(poissons):
        if poisson.contamine:
            continue

        for autre_poisson in poissons:
            if autre_poisson.contamine:
                d = distance(poisson.position, autre_poisson.position)

                if d < rayon_contamination:
                    direction_variation = autre_poisson.vitesse
                    norme = np.linalg.norm(direction_variation)

                    if norme != 0:
                        direction_variation = direction_variation / norme

                    variation = intensite_variation * direction_variation
                    nouveaux_contamines.append((poisson, variation))
                    break

    for poisson, variation in nouveaux_contamines:
        poisson.contaminer(variation)


def update(frame):
    global quiver

    if frame % periode_propagation == 0:
        propager_trafalgar()

    for poisson in poissons:
        poisson.update(dt=dt)

    positions, directions, couleurs = get_positions_vitesses_couleurs()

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
        colors=couleurs
    )

    return quiver,


ani = animation.FuncAnimation(
    fig,
    update,
    frames=300,
    interval=100,
    blit=False
)

plt.show()