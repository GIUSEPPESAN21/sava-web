"""Promociones de la web: cuándo están vigentes. El porcentaje y la fecha están en content.py."""
from datetime import date, datetime, time
from zoneinfo import ZoneInfo

BOGOTA = ZoneInfo("America/Bogota")


def hoy() -> date:
    """Fecha de hoy en Colombia (el servidor de Streamlit usa otra zona horaria)."""
    return datetime.now(BOGOTA).date()


def vigente(hasta: date, fecha: date | None = None) -> bool:
    """La promoción vale hasta el final del día `hasta`, hora de Colombia."""
    return (fecha or hoy()) <= hasta


def cierre(hasta: date) -> str:
    """Último segundo de la promoción en Colombia (ISO 8601), para la cuenta regresiva."""
    return datetime.combine(hasta, time(23, 59, 59), BOGOTA).isoformat()


def mensaje_con_descuento(mensaje: str, frase: str) -> str:
    """Agrega la frase de la promoción a la primera oración de un mensaje de WhatsApp."""
    primera, punto, resto = mensaje.partition(". ")
    return f"{primera} {frase}{punto}{resto}"
