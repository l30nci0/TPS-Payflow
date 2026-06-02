from payflow_pago import procesar_pago


def test_pago_exitoso():

    resultado = procesar_pago(
        usuario_id=1,
        concepto="Renta",
        monto=3500,
        saldo=5000
    )

    assert resultado["estado"] == "Exitoso"
    assert resultado["saldo"] == 1485
    assert resultado["folio"].startswith("PAGO-RENTA-")


def test_saldo_insuficiente_por_comision():

    resultado = procesar_pago(
        usuario_id=2,
        concepto="Internet",
        monto=1000,
        saldo=1010
    )

    assert resultado["estado"] == "Rechazado"
    assert resultado["mensaje"] == "Fondos insuficientes"
    assert resultado["saldo"] == 1010


def test_concepto_invalido():

    resultado = procesar_pago(
        usuario_id=3,
        concepto="Netflix",
        monto=500,
        saldo=2000
    )

    assert resultado["estado"] == "Rechazado"
    assert resultado["mensaje"] == "Concepto inválido"
    assert resultado["saldo"] == 2000


def test_pago_internet_sin_comision():

    resultado = procesar_pago(
        usuario_id=4,
        concepto="Internet",
        monto=1000,
        saldo=1000
    )

    assert resultado["estado"] == "Exitoso"
    assert resultado["saldo"] == 0
    assert resultado["folio"].startswith("PAGO-INTERNET-")