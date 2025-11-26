"""Interfaces (Protocols) que representan capacidades de los dispositivos."""
from __future__ import annotations

from typing import Protocol, runtime_checkable


@runtime_checkable
class Medible(Protocol):
    def leer_valor(self) -> float: ...


@runtime_checkable
class Conmutable(Protocol):
    """Permite activar o desactivar el dispositivo mediante métodos polimórficos."""

    def encender(self) -> None: ...

    def apagar(self) -> None: ...


@runtime_checkable
class Actualizable(Protocol):
    def actualizar_firmware(self, version: str) -> None: ...
