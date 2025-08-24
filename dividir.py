# -*- coding: utf-8 -*-
def dividir_dos(a: float, b: float) -> float:
    """Retorna la división a / b.
    Lanza ZeroDivisionError si b == 0."""
    if b == 0:
        raise ZeroDivisionError("No se puede dividir entre cero.")
    return a / b