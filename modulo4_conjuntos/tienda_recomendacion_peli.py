# Tres tiendas con sus productos (cada una es un conjunto)
tienda_centro = {"Monitor", "Teclado", "Mouse", "Laptop"}
tienda_norte = {"Teclado", "Webcam", "Laptop", "Microfono"}
tienda_sur = {"Monitor", "Impresora", "Mouse", "Laptop"}

# Unión: todos los productos disponibles en al menos una tienda
catalogo_completo = tienda_centro.union(tienda_norte, tienda_sur)
# Intersección: productos que están en las tres tiendas
productos_comunes = tienda_centro.intersection(tienda_norte, tienda_sur)

# Diferencia: productos exclusivos de cada tienda (no están en las otras dos)
solo_centro = tienda_centro.difference(tienda_norte | tienda_sur)
solo_norte = tienda_norte - (tienda_centro | tienda_sur)
solo_sur = tienda_sur - (tienda_centro | tienda_norte)

# Ver si dos tiendas no comparten ningún producto
sin_relacion = tienda_norte.isdisjoint(tienda_sur)

# Preferencias de películas por género (conjuntos)
usuario1 = {"Accion", "Drama", "Sci-Fi"}
usuario2 = {"Drama", "Romance", "Comedia"}
usuario3 = {"Sci-Fi", "Accion", "Aventura"}

# Operadores con conjuntos: & = intersección, | = unión, < = subconjunto
comunes_1_2 = usuario1 & usuario2
universo_cine = usuario1 | usuario2 | usuario3
# ¿El usuario3 solo ve géneros que están en el universo total?
es_subgrupo = usuario3 < universo_cine

# Mostrar resultados finales
print(f"Total productos únicos: {len(catalogo_completo)}")
print(f"Productos en todas las sucursales: {productos_comunes}")
print(f"Exclusivo Centro: {solo_centro}")
print(f"¿Norte y Sur no comparten nada?: {sin_relacion}")
print(f"Gustos comunes User 1 y 2: {comunes_1_2}")
print(f"¿User 3 está dentro del universo?: {es_subgrupo}")
