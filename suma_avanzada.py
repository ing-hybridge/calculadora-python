# -*- coding: utf-8 -*-
from typing import Iterable

def sumar_varios(numeros: Iterable[float]) -> float:
    """Suma una cantidad N de números y retorna el total."""
    total = 0.0
    for n in numeros:
        total += float(n)
    return total