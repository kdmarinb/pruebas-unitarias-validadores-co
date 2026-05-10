import re

def validar_cedula(cedula: str) -> bool:
    """Valida que la cédula colombiana contenga solo entre 6 y 10 dígitos numéricos."""
    if not isinstance(cedula, str):
        raise TypeError("La cédula debe ser una cadena de texto.")
    return bool(re.fullmatch(r"^\d{6,10}$", cedula.strip()))

def calcular_iva(monto_base: float, porcentaje: float = 0.19) -> float:
    """Calcula el valor del IVA (19% por defecto) para un monto dado."""
    if monto_base < 0:
        raise ValueError("El monto base no puede ser negativo.")
    return round(monto_base * porcentaje, 2)

def parsear_monto_co(monto_str: str) -> float:
    """Convierte un string de moneda formato CO ($ 1.250.000,50) a float."""
    if not isinstance(monto_str, str):
        raise TypeError("El monto debe ser una cadena de texto.")
    if not monto_str.strip():
        return 0.0
    
    monto_limpio = monto_str.replace("$", "").replace(" ", "")
    monto_limpio = monto_limpio.replace(".", "")
    monto_limpio = monto_limpio.replace(",", ".")
    
    try:
        return float(monto_limpio)
    except ValueError:
        raise ValueError("Formato de monto inválido.")
    

