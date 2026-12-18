from typing import Callable, Any
from dataclasses import dataclass


@dataclass
class Box[T]:
    data: T

    def get(self) -> T:
        return self.data

    def set(self, valor: T) -> None:
        self.data = valor


@dataclass
class Variavel[T, E]:
    data: T
    getter: Callable[[T], E]
    setter: Callable[[T, E], Any]

    def get(self) -> E:
        return self.getter(self.data)

    def set(self, valor: E) -> None:
        self.setter(self.data, valor)
