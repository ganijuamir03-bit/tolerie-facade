"""
Répartition des rangées de perçages — règle maison.

Les cotes des plans clients sont souvent arrondies : « 60 + n × A + 60 »
ne retombe pas forcément sur la longueur. Règle :

  1. la pièce est faite à la COTE EXTÉRIEURE (longueur du plan) ;
  2. les distances au bord (premier et dernier trou) sont gardées ;
  3. le pas est recalculé pour répartir exactement les trous entre les deux.

Le pas nominal lu sur le plan sert seulement à trouver le nombre de trous
quand il n'est pas donné, et à signaler l'écart.
"""
from __future__ import annotations
from dataclasses import dataclass


@dataclass
class Rangee:
    y: float                      # position dans la largeur dépliée
    bord: float                   # distance bord -> 1er trou (axe)
    bord_fin: float | None = None # distance dernier trou -> bord (défaut = bord)
    nombre: int | None = None     # nombre de trous
    pas: float | None = None      # pas nominal lu sur le plan (cote A)
    forme: str = "trou"           # "trou" ou "oblong"
    diametre: float | None = None
    longueur: float | None = None # oblong
    largeur: float | None = None  # oblong
    angle: float = 0.0            # oblong


def repartir(r: Rangee, longueur_piece: float) -> dict:
    """Renvoie les X des trous + infos (pas exact, écart au nominal)."""
    if not longueur_piece:
        raise ValueError("Rangée : longueur de pièce manquante.")
    b0 = float(r.bord)
    b1 = float(r.bord_fin if r.bord_fin is not None else r.bord)
    utile = longueur_piece - b0 - b1
    if utile < 0:
        raise ValueError(f"Rangée : distances au bord ({b0} + {b1}) > longueur {longueur_piece}.")

    n = int(r.nombre) if r.nombre else None
    if n is None:
        if not r.pas:
            raise ValueError("Rangée : donne le nombre de trous ou le pas.")
        n = max(1, round(utile / float(r.pas))) + 1
    if n < 1:
        raise ValueError("Rangée : nombre de trous ≥ 1.")

    if n == 1:
        xs, pas_exact = [b0], None
    else:
        pas_exact = utile / (n - 1)
        xs = [b0 + i * pas_exact for i in range(n)]

    ecart = None
    if r.pas and pas_exact is not None:
        ecart = round((pas_exact - float(r.pas)) * (n - 1), 3)  # écart cumulé sur la rangée
    return {
        "x": [round(x, 3) for x in xs],
        "nombre": n,
        "pas_exact": round(pas_exact, 3) if pas_exact is not None else None,
        "pas_nominal": r.pas,
        "ecart_cumule": ecart,
    }
