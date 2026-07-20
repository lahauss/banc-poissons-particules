import matplotlib.pyplot as plt
import numpy as np
import matplotlib.animation as animation
from mpl_toolkits.mplot3d.art3d import Line3DCollection
from poisson import Poisson


num_poissons = 120
dt = 0.1
longueur_fleche = 0.08

rayon_vision = 0.35
angle_vision_degres = 60
demi_angle = np.radians(angle_vision_degres / 2)

rayon_repulsion = 0.07
rayon_alignement = 0.16

k_repulsion = 0.05
k_alignement = 0.04
k_attraction = 0.02

vitesse_constante = 0.12
max_liens_affiches = 250

poissons = [Poisson() for _ in range(num_poissons)]

fig = plt.figure()
ax = fig.add_subplot(projection="3d")

ax.set_title("Partie 5 - Réseau d'influence visuel")
ax.set(xlim3d=(0, 1), xlabel="X")
ax.set(ylim3d=(0, 1), ylabel="Y")
ax.set(zlim3d=(0, 1), zlabel="Z")


def normaliser(vecteur, norme_voulue):
    norme = np.linalg.norm(vecteur)

    if norme == 0:
        return vecteur

    return norme_voulue * vecteur / norme


def angle_entre(v1, v2):
    norme1 = np.linalg.norm(v1)
    norme2 = np.linalg.norm(v2)

    if norme1 == 0 or norme2 == 0:
        return np.pi

    cos_angle = np.dot(v1, v2) / (norme1 * norme2)
    cos_angle = np.clip(cos_angle, -1, 1)

    return np.arccos(cos_angle)


def poissons_visibles(i, positions, vitesses):
    visibles = []

    position_i = positions[i]
    vitesse_i = vitesses[i]

    for j in range(len(poissons)):
        if i == j:
            continue

        vecteur = positions[j] - position_i
        distance = np.linalg.norm(vecteur)

        if distance == 0 or distance > rayon_vision:
            continue

        angle = angle_entre(vitesse_i, vecteur)

        if angle < demi_angle:
            visibles.append((j, distance))

    return visibles


def appliquer_reseau_influence():
    positions = np.array([poisson.position for poisson in poissons])
    vitesses = np.array([poisson.vitesse for poisson in poissons])

    nouvelles_vitesses = []
    liens = []

    for i, poisson in enumerate(poissons):
        visibles = poissons_visibles(i, positions, vitesses)

        force_repulsion = np.zeros(3)
        force_alignement = np.zeros(3)
        force_attraction = np.zeros(3)

        nb_alignement = 0
        nb_attraction = 0

        for j, distance in visibles:
            vecteur = positions[j] - positions[i]
            direction = vecteur / distance

            if len(liens) < max_liens_affiches:
                liens.append([positions[i], positions[j]])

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

    return liens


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

reseau = None


def update(frame):
    global quiver, reseau

    liens = appliquer_reseau_influence()

    for poisson in poissons:
        poisson.update(dt=dt)

    positions, directions, couleurs = get_positions_vitesses_couleurs()

    quiver.remove()

    if reseau is not None:
        reseau.remove()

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

    if len(liens) > 0:
        reseau = Line3DCollection(liens, linewidths=0.3)
        ax.add_collection3d(reseau)
    else:
        reseau = None

    return quiver,


ani = animation.FuncAnimation(
    fig,
    update,
    frames=300,
    interval=100,
    blit=False
)

plt.show()