# Diccionario anidado: cada región tiene sus ventas por trimestre (Q1 a Q4)
ventas_por_region = {
    "Norte": {"Q1": 15000, "Q2": 18000, "Q3": 12000, "Q4": 20000},
    "Sur": {"Q1": 9000, "Q2": 11000, "Q3": 10000, "Q4": 13000},
    "Este": {"Q1": 22000, "Q2": 21000, "Q3": 25000, "Q4": 28000},
    "Oeste": {"Q1": 14000, "Q2": 13000, "Q3": 15000, "Q4": 14000}
}

# 1. Total anual por región: sumamos los valores de cada trimestre
totales_regionales = {}
for region, trimestres in ventas_por_region.items():
    totales_regionales[region] = sum(trimestres.values())

# 2. Región con mayores ventas usando lambda para comparar por el total
mejor_region = max(totales_regionales.items(), key=lambda x: x[1])

# 3. Totales por trimestre acumulando sobre todas las regiones
ventas_trimestrales = {"Q1": 0, "Q2": 0, "Q3": 0, "Q4": 0}
for trimestres in ventas_por_region.values():
    for trimestre, monto in trimestres.items():
        ventas_trimestrales[trimestre] += monto

# 4. Porcentaje de participación de cada región sobre el total general
gran_total = sum(totales_regionales.values())
porcentajes = {region: round((total / gran_total) * 100, 2)
               for region, total in totales_regionales.items()}

# 5. Reporte ordenado de mayor a menor ventas
print("REPORTE DE VENTAS ANUALES")
reporte = sorted(totales_regionales.items(), key=lambda x: x[1], reverse=True)

for region, total in reporte:
    print(f"Región: {region:6} | Total: ${total:7} | Participación: {porcentajes[region]}%")

print(f"\nRegión con mayores ventas: {mejor_region[0]} (${mejor_region[1]})")
