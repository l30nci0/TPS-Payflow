from datetime import datetime

COMISION = 15.0
CONCEPTOS_VALIDOS = ["Renta", "Internet", "Luz"]


def obtener_comision(concepto):

    if concepto == "Internet":
        return 0.0

    return COMISION


# Capa Superior - Validación
def validar_pago(saldo, monto, concepto):

    comision = obtener_comision(concepto)

    return saldo >= (monto + comision)


# Capa Inferior - Cálculo
def calcular_nuevo_saldo(saldo, monto, concepto):

    comision = obtener_comision(concepto)

    return saldo - monto - comision


# Capa Media - Comprobante
def generar_folio(concepto):

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")

    return f"PAGO-{concepto.upper()}-{timestamp}"


# Flujo principal del negocio
def procesar_pago(usuario_id, concepto, monto, saldo):

    if concepto not in CONCEPTOS_VALIDOS:
        return {
            "estado": "Rechazado",
            "mensaje": "Concepto inválido",
            "saldo": saldo
        }

    if not validar_pago(saldo, monto, concepto):
        return {
            "estado": "Rechazado",
            "mensaje": "Fondos insuficientes",
            "saldo": saldo
        }

    nuevo_saldo = calcular_nuevo_saldo(
        saldo,
        monto,
        concepto
    )

    folio = generar_folio(concepto)

    return {
        "estado": "Exitoso",
        "folio": folio,
        "saldo": nuevo_saldo
    }