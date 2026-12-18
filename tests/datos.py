"""Datos de prueba. La función devuelve un dict nuevo cada vez,
así ningún test modifica los datos de otro."""


def nueva_reserva(**cambios) -> dict:
    reserva = {
        "firstname": "Leonardo",
        "lastname": "Perez",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-15"},
        "additionalneeds": "Breakfast",
    }
    reserva.update(cambios)
    return reserva