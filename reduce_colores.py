"""
reduce_colores.py - Reduce los colores de una imagen usando K-means.

Uso:
    python reduce_colores.py <imagen> <numero_de_colores>

Ejemplo:
    python reduce_colores.py foto.jpg 32

Crea un archivo "<nombre>_32col.png" en la misma carpeta que la imagen original
(PNG indexado, que es el formato que aprovecha tener pocos colores) y muestra
cuanto se ha reducido el tamano.
"""

import sys
import os
import numpy as np
from PIL import Image

def init_centroides(X, K):
    # Cojo K pixeles al azar como colores iniciales
    i = np.random.permutation(len(X))[:K]
    return X[i]


def asignar(X, centroides):
    # Cada pixel al centroide más cercano (bucle sobre los K centroides)
    K = len(centroides)
    dist = np.zeros((len(X), K))
    for k in range(K):
        dist[:, k] = np.sqrt(((X - centroides[k]) ** 2).sum(axis=1))
    return dist.argmin(axis=1)


def mover_centroides(X, idx, K):
    # Cada centroide pasa a ser la media de sus pixeles
    nuevos = np.zeros((K, 3))
    for k in range(K):
        grupo = X[idx == k]
        if len(grupo) > 0:
            nuevos[k] = grupo.mean(axis=0)
    return nuevos


def kmeans(X, K, iters=10):
    c = init_centroides(X, K)
    for _ in range(iters):
        idx = asignar(X, c)
        c = mover_centroides(X, idx, K)
    return c, idx


def reducir(ruta, K):
    img = Image.open(ruta).convert("RGB")
    arr = np.array(img)
    alto, ancho, _ = arr.shape
    X = arr.reshape(-1, 3).astype(float) # Lista de pixeles

    c, idx = kmeans(X, K)
    c = c.astype("uint8")

    # Guardo como PNG indexado: solo el indice de cada pixel + la paleta de K colores
    salida = Image.fromarray(idx.reshape(alto, ancho).astype("uint8"), mode="P")
    paleta = c.reshape(-1).tolist()
    paleta += [0] * (768 - len(paleta)) # PIL espera 256 colores (256*3 = 768 valores)
    salida.putpalette(paleta)

    base = os.path.splitext(ruta)[0]
    destino = f"{base}_{K}col.png"
    salida.save(destino)
    return destino

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python reduce_colores.py <imagen> <numero_de_colores>")
        sys.exit(1)

    ruta = sys.argv[1]
    K = int(sys.argv[2])

    if not os.path.exists(ruta):
        print(f"No encuentro la imagen: {ruta}")
        sys.exit(1)

    destino = reducir(ruta, K)

    # Comparar tamanos
    t_orig = os.path.getsize(ruta) / 1024
    t_nuevo = os.path.getsize(destino) / 1024
    print(f"Imagen reducida a {K} colores -> {destino}")
    print(f"  {t_orig:.1f} KB  ->  {t_nuevo:.1f} KB   ({(1 - t_nuevo / t_orig) * 100:.1f}% menos)")