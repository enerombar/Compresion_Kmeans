# Compresión de imágenes con K-means

Reduce el número de colores de una imagen usando el algoritmo K-means, implementado
a mano con NumPy (sin sklearn). La idea la saqué de un ejercicio del curso de ML de
Andrew Ng, pero quería montarlo entero por mi cuenta para entenderlo bien.

Cada píxel es un punto (R, G, B). K-means los agrupa en K grupos y repinta cada píxel
con el color medio de su grupo, así que la imagen pasa de tener millones de colores a solo K.

## Requisitos

```
pip install numpy pillow matplotlib
```

## Uso

Para reducir una imagen desde la terminal:

```
python reduce_colores.py <imagen> <numero_de_colores>
```

El segundo argumento es a cuántos colores quieres reducir, el que sea (2, 8, 16, 64...).
Por ejemplo:

```
python reduce_colores.py foto.jpg 32
```

reduce `foto.jpg` a 32 colores y guarda `foto_32col.png` en la misma carpeta que la
original. Al terminar imprime cuánto ha bajado de tamaño.

En el notebook `compresion_kmeans.ipynb` está el algoritmo explicado paso a paso, la
comparación entre varios valores de K y la parte de cuánto se reduce el tamaño en disco.
Para usar otra imagen basta con cambiar la variable `ejemplo` (del 1 al 5) al principio.

## Carpetas

Las imágenes de prueba están en `fotos/`, una carpeta por ejemplo (`foto_ejemplo_1` ...
`foto_ejemplo_5`). Dentro de cada una está la foto original y sus versiones reducidas a
8, 16 y 32 colores.

## Notas

El resultado conviene guardarlo en PNG, no en JPG. El JPG está hecho para fotos con
degradados suaves, y K-means deja zonas planas con bordes marcados que el JPG comprime
mal (a veces ocupa incluso más que la original). El PNG indexado es el que de verdad
aprovecha tener pocos colores.

Con imágenes grandes (más de 1 o 2 megapíxeles) el algoritmo va lento, porque recorre
todos los píxeles en cada iteración. Si pasa, mejor reducir la resolución antes.