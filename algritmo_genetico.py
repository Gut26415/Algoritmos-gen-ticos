import random
import string

OBJETIVO = "ALGORITMO GENETICO"
TAMANIO_POBLACION = 200
TASA_MUTACION = 0.01
MAX_GENERACIONES = 1000

CARACTERES = string.ascii_uppercase + " "


def crear_individuo():
    """Genera una frase aleatoria"""
    return ''.join(random.choice(CARACTERES) for _ in range(len(OBJETIVO)))


def calcular_fitness(individuo):
    """
    Fitness = cantidad de letras correctas
    """
    aciertos = 0

    for i in range(len(OBJETIVO)):
        if individuo[i] == OBJETIVO[i]:
            aciertos += 1

    return aciertos


def seleccionar_padre(poblacion):
    """
    Selección por torneo
    """
    torneo = random.sample(poblacion, 5)
    torneo.sort(key=lambda x: x["fitness"], reverse=True)
    return torneo[0]["genes"]


def crossover(padre1, padre2):
    """
    Cruce entre dos padres
    """
    hijo = ""

    for i in range(len(OBJETIVO)):
        if random.random() < 0.5:
            hijo += padre1[i]
        else:
            hijo += padre2[i]

    return hijo


def mutar(individuo):
    """
    Cambia caracteres aleatoriamente
    """
    nuevo = ""

    for caracter in individuo:
        if random.random() < TASA_MUTACION:
            nuevo += random.choice(CARACTERES)
        else:
            nuevo += caracter

    return nuevo

poblacion = []

for _ in range(TAMANIO_POBLACION):
    individuo = crear_individuo()

    poblacion.append({
        "genes": individuo,
        "fitness": calcular_fitness(individuo)
    })

generacion = 0

while generacion < MAX_GENERACIONES:

    poblacion.sort(key=lambda x: x["fitness"], reverse=True)

    mejor = poblacion[0]

    print(f"Generación {generacion}")
    print(f"Mejor individuo: {mejor['genes']}")
    print(f"Aciertos: {mejor['fitness']}/{len(OBJETIVO)}")
    print("-" * 40)

    if mejor["genes"] == OBJETIVO:
        print("Frase descifrada correctamente")
        break

    nueva_poblacion = []

    elite = poblacion[:20]
    nueva_poblacion.extend(elite)

    while len(nueva_poblacion) < TAMANIO_POBLACION:

        padre1 = seleccionar_padre(poblacion)
        padre2 = seleccionar_padre(poblacion)

        hijo = crossover(padre1, padre2)
        hijo = mutar(hijo)

        nueva_poblacion.append({
            "genes": hijo,
            "fitness": calcular_fitness(hijo)
        })

    poblacion = nueva_poblacion
    generacion += 1

print("\nProceso terminado.")