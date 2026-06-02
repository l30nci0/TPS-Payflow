from payflow_pago import obtener_comision

def test_comision_renta():
    assert obtener_comision("Renta") == 15.0

def test_comision_luz():
    assert obtener_comision("Luz") == 15.0

def test_comision_internet():
    assert obtener_comision("Internet") == 0.0