import re

# ============================================================
# PALABRAS Y CONDICIONES DE EVALUACIÓN
# ============================================================

PALABRAS_NO_VALIDAS = [
    "rápido", "lento", "fácil", "difícil", "bueno", "malo",
    "aceptable", "adecuado", "robusto", "eficiente", "seguro",
    "amigable", "intuitivo", "flexible", "óptimo", "moderno",
    "simple", "complejo", "amplio", "reducido", "atractivo",
    "escalable", "confiable", "estable", "potente", "ligero"
]

PALABRAS_NO_REALISTAS = [
    "imposible", "infinito", "nunca", "siempre", "100%",
    "cero errores", "sin fallas", "perfecto", "ilimitado"
]

PALABRAS_IMPORTANCIA = [
    "usuario", "cliente", "docente", "administrador", "gerente",
    "coordinación", "stakeholder", "negocio", "empresa", "área",
    "equipo", "solicitado por", "necesidad de", "para que",
    "con el fin de"
]


# ============================================================
# FUNCIONES PARA COMPROBAR LOS CRITERIOS
# ============================================================

def comprobar_especifico(requisito):
    texto = requisito.lower()

    for palabra in PALABRAS_NO_VALIDAS:
        if palabra in texto:
            print("   ⚠️ Palabra no recomendada:", palabra)
            return False

    return True


def comprobar_medible(requisito):
    # Busca números dentro del requisito
    if re.search(r"\d+", requisito):
        return True

    # También acepta porcentajes
    if "%" in requisito:
        return True

    return False


def comprobar_verificable(requisito):
    texto = requisito.lower()

    condiciones = [
        "cuando",
        "si ",
        "debe",
        "máximo",
        "mínimo",
        "menos de",
        "más de",
        "al menos",
        "exactamente"
    ]

    for condicion in condiciones:
        if condicion in texto:
            return True

    return False


def comprobar_identificable(requisito):
    requisito = requisito.strip()

    # Ejemplo válido: REQ-001
    patron = r"^REQ-\d{3,}"

    return bool(re.match(patron, requisito))


def comprobar_alcanzable(requisito):
    texto = requisito.lower()

    for palabra in PALABRAS_NO_REALISTAS:
        if palabra in texto:
            print("   ⚠️ Posible meta no realista:", palabra)
            return False

    return True


def comprobar_relevante(requisito):
    texto = requisito.lower()

    for palabra in PALABRAS_IMPORTANCIA:
        if palabra in texto:
            return True

    return False


# ============================================================
# EVALUACIÓN COMPLETA
# ============================================================

def analizar_requisito(requisito):

    resultado = {
        "texto": requisito,
        "Específico": comprobar_especifico(requisito),
        "Medible": comprobar_medible(requisito),
        "Verificable": comprobar_verificable(requisito),
        "Identificable": comprobar_identificable(requisito),
        "Alcanzable": comprobar_alcanzable(requisito),
        "Relevante": comprobar_relevante(requisito)
    }

    puntos = 0

    for criterio, valor in resultado.items():
        if criterio != "texto" and valor:
            puntos += 1

    resultado["puntaje"] = puntos

    return resultado


# ============================================================
# REQUISITOS PARA REALIZAR LAS PRUEBAS
# ============================================================

lista_requisitos = [
    "El sistema debe ser rápido.",
    "El login debe ser seguro y fácil.",
    "REQ-001: El sistema debe responder en menos de 2 segundos cuando el usuario busca un libro.",
    "El sistema no debe caerse nunca.",
    "REQ-042: Las búsquedas devuelven resultados en máximo 2 segundos para catálogos de hasta 100,000 libros."
]


# ============================================================
# MOSTRAR RESULTADOS
# ============================================================

CRITERIOS_TOTALES = 6

print("\n" + "=" * 60)
print("EVALUACIÓN DE REQUISITOS SMART-V")
print("=" * 60)

for requisito in lista_requisitos:

    resultado = analizar_requisito(requisito)

    # Se considera correcto si obtiene al menos 5 de 6 puntos
    if resultado["puntaje"] >= 5:
        estado = "✅"
    else:
        estado = "❌"

    print(f"\n{estado} [{resultado['puntaje']}/{CRITERIOS_TOTALES}]")
    print("Requisito:", resultado["texto"])

    criterios = [
        "Específico",
        "Medible",
        "Verificable",
        "Identificable",
        "Alcanzable",
        "Relevante"
    ]

    for criterio in criterios:

        if resultado[criterio]:
            simbolo = "✔️"
        else:
            simbolo = "✘"

        print(f"   {simbolo} {criterio}")


# ============================================================
# REVISAR SOLAMENTE ALCANZABLE
# ============================================================

print("\n" + "=" * 60)
print("REVISIÓN DEL CRITERIO: ALCANZABLE")
print("=" * 60)

for requisito in lista_requisitos:

    if comprobar_alcanzable(requisito):
        print("✔️ Alcanzable ->", requisito)
    else:
        print("✘ No alcanzable ->", requisito)


# ============================================================
# REVISAR SOLAMENTE RELEVANTE
# ============================================================

print("\n" + "=" * 60)
print("REVISIÓN DEL CRITERIO: RELEVANTE")
print("=" * 60)

for requisito in lista_requisitos:

    if comprobar_relevante(requisito):
        print("✔️ Relevante ->", requisito)
    else:
        print("✘ No relevante ->", requisito)