from typing import Callable, Generator

from ficha_ghanor.widget.variavel import Variavel


class FichaBase:
    def __init__(self, modified_callback: Callable[..., None] | None = None):
        self._data = {}
        self._modified_callback = modified_callback

    def _iter_data(self) -> Generator[Variavel, None, None]:
        def _iter(obj: dict):
            for value in obj.values():
                if isinstance(value, dict):
                    yield from _iter(value)
                elif isinstance(value, Variavel):
                    yield value

        yield from _iter(self._data)

    def to_dict(self) -> dict:
        def _to_dict(obj: dict):
            result = {}

            for key, value in obj.items():
                if isinstance(value, dict):
                    result[key] = _to_dict(value)
                elif isinstance(value, Variavel):
                    result[key] = value.get()

            return result

        return _to_dict(self._data)

    def carregar(self, data: dict) -> None:
        def _carregar(_data: dict, obj: dict) -> None:
            for key, value in obj.items():
                if key not in _data:
                    continue

                variavel = _data[key]

                if isinstance(value, dict):
                    _carregar(variavel, value)
                elif isinstance(variavel, Variavel):
                    variavel.set(value)

        _carregar(self._data, data)

    def registrar_rastreamento(self) -> None:
        for variavel in self._iter_data():
            if hasattr(variavel.data, "trace_add"):
                variavel.data.trace_add(
                    "write",
                    self._campo_alterado,
                )

    def _campo_alterado(self, *args, **kwargs) -> None:
        if self._modified_callback is not None:
            self._modified_callback()
