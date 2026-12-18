import unicodedata

def _valida_float(valor: str) -> bool:
    try:
        float(valor)
        return True
    except ValueError:
        return False


def valida_int_positivo(valor: str) -> bool:
    return valor.isnumeric()


def valida_int_parcial(valor: str) -> bool:
    if valor in ("", "-"):
        return True

    return valor.isnumeric() or (valor.startswith("-") and valor[1:].isnumeric())


def valida_numero(valor: str) -> bool:
    if not valor:
        return True
    return _valida_float(valor)


def valida_numero_restrito(valor: str) -> bool:
    if not valor:
        return False
    return _valida_float(valor)


def converter_int(valor: str) -> int:
    return int(valor) if valor not in ("", "-") else 0

def normalizar_texto(texto: str) -> str:
    texto = unicodedata.normalize("NFD", texto.casefold())

    return "".join(
        c for c in texto
        if unicodedata.category(c) != "Mn"
    )
        
