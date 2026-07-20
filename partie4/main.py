import matplotlib.pyplot as plt
import numpy as np
import matplotlib.animation as animation
from scipy.spatial import cKDTree
from poisson import Poisson


num_poissons = 180
dt = 0.1
longueur_fleche = 0.08

nombre_voisins = 6

rayon_repulsion = 0.07
rayon_alignement = 0.16

k_repulsion = 0.05
k_alignement = 0.04
k_attraction = 0.02

vitesse_constante = 0.12

poissons = [Poisson() for _ in range(num_poissons)]

fig = plt.figure()
ax = fig.add_subplot(projection="3d")

ax.set_title("Partie 4 - Influence des 6 voisins les plus proches")
ax.set(xlim3d=(0, 1), xlabel="X")
ax.set(ylim3d=(0, 1), ylabel="Y")
ax.set(zlim3d=(0, 1), zlabel="Z")


def normaliser(vecteur, norme_voulue):
    norme = np.linalg.norm(vecteur)

    if norme == 0:
        return vecteur

    return norme_voulue * vecteur / norme


def appliquer_regles_six_voisins():
    positions = np.array([poisson.position for poisson in poissons])
    vitesses = np.array([poisson.vitesse for poisson in poissons])

    arbre = cKDTree(positions)
    nouvelles_vitesses = []

    for i, poisson in enumerate(poissons):
        distances, indices = arbre.query(poisson.position, k=nombre_voisins + 1)

        indices_voisins = indices[1:]
        distances_voisins = distances[1:]

        force_repulsion = np.zeros(3)
        force_alignement = np.zeros(3)
        force_attraction = np.zeros(3)

        nb_alignement = 0
        nb_attraction = 0

        for distance, j in zip(distances_voisins, indices_voisins):
            if distance == 0:
                continue

            vecteur = positions[j] - positions[i]
            direction = vecteur / distance

            if distance < rayon_repulsion:
                force_repulsion -= k_repulsion * direction

            elif distance < rayon_alignement:
                force_alignement += vitesses[j]
                nb_alignement += 1

            else:
                force_attraction += k_attraction * direction
                nb_attraction += 1

        if nb_alignement > 0:
            force_alignement = k_alignement * force_alignement / nb_alignement

        if nb_attraction > 0:
            force_attraction = force_attraction / nb_attraction

        nouvelle_vitesse = poisson.vitesse + force_repulsion + force_alignement + force_attraction
        nouvelle_vitesse = normaliser(nouvelle_vitesse, vitesse_constante)

        nouvelles_vitesses.append(nouvelle_vitesse)

    for poisson, nouvelle_vitesse in zip(poissons, nouvelles_vitesses):
        poisson.vitesse = nouvelle_vitesse


def get_positions_vitesses_couleurs():
    positions = np.array([poisson.position for poisson in poissons])
    vitesses = np.array([poisson.vitesse for poisson in poissons])

    normes = np.linalg.norm(vitesses, axis=1, keepdims=True)
    normes[normes == 0] = 1

    directions = vitesses / normes
    couleurs = ["pink" for _ in poissons]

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


def update(frame):
    global quiver

    appliquer_regles_six_voisins()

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