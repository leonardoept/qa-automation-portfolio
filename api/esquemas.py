"""Esquemas JSON para validar la forma de las respuestas, no solo los valores."""

FECHA = {"type": "string", "pattern": r"^\d{4}-\d{2}-\d{2}$"}

BOOKING_SCHEMA = {
    "type": "object",
    "required": ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"],
    "properties": {
        "firstname": {"type": "string"},
        "lastname": {"type": "string"},
        "totalprice": {"type": "integer"},
        "depositpaid": {"type": "boolean"},
        "bookingdates": {
            "type": "object",
            "required": ["checkin", "checkout"],
            "properties": {"checkin": FECHA, "checkout": FECHA},
        },
        "additionalneeds": {"type": "string"},
    },
    "additionalProperties": False,
}

CREAR_BOOKING_SCHEMA = {
    "type": "object",
    "required": ["bookingid", "booking"],
    "properties": {
        "bookingid": {"type": "integer"},
        "booking": BOOKING_SCHEMA,
    },
}