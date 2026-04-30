# Catálogo de películas: cada película es (título, director, año, puntuación)
catalogo = (
    ("Scary Movie", "Keenen Ivory Wayans", 2000, 6.3),
    ("Grown Ups", "Dennis Dugan", 2010, 6.0),
    ("Titanic", "James Cameron", 1997, 7.8),
    ("Interstellar", "Christopher Nolan", 2014, 8.6)
)

# Mostrar todo el catálogo usando desempaquetado en el bucle
print("Catálogo Completo")
for titulo, director, anio, puntuacion in catalogo:
    print(f"Película: {titulo} | Director: {director} | Año: {anio} | Score: {puntuacion}")

# Separar la primera película del resto con el operador *
primera, *resto = catalogo
print(f"\nPrimera película: {primera[0]}")

# Buscar todas las películas de un director específico
def buscar_por_director(nombre_director):
    encontradas = []
    for peli in catalogo:
        if peli[1] == nombre_director:   # el director está en la posición 1
            encontradas.append(peli)
    return tuple(encontradas)  # devuelve una tupla con las coincidencias

# Calcular puntuación mínima, máxima y promedio
def obtener_estadisticas():
    puntajes = [peli[3] for peli in catalogo]  # la puntuación está en la posición 3
    minima = min(puntajes)
    maxima = max(puntajes)
    promedio = sum(puntajes) / len(puntajes)
    return minima, maxima, promedio

# Probar la búsqueda por director
print("\nPelículas de Christopher Nolan:")
for peli in buscar_por_director("Christopher Nolan"):
    print(f"- {peli[0]}")

# Desempaquetar las estadísticas y mostrarlas
peor, mejor, media = obtener_estadisticas()
print(f"\nEstadísticas: Mínimo = {peor} | Máximo = {mejor} | Promedio = {media:.2f}")
