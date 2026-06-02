from payflow_pago import procesar_pago

def test_pago_luz_exitoso():

    resultado = procesar_pago(
        usuario_id=5,
        concepto="Luz",
        monto=500,
        saldo=1000
    )

    assert resultado["estado"] == "Exitoso"


def test_pago_renta_exitoso():

    resultado = procesar_pago(
        usuario_id=6,
        concepto="Renta",
        monto=1000,
        saldo=2000
    )

    assert resultado["estado"] == "Exitoso"