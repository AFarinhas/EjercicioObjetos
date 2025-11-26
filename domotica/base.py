"""Definición de la clase base abstracta ``Dispositivo``."""
from __future__ import annotations

from abc import ABC, abstractmethod

from .common import Utils, DatoInvalido


class Dispositivo(ABC):
    """Clase base para todos los dispositivos del sistema."""

    def __init__(self, id_disp: str, nombre: str, fabricante: str) -> None:
        if not Utils.validar_id(id_disp):
            raise DatoInvalido(f"ID generado inválido: '{id_disp}'")
        if not isinstance(nombre, str) or not nombre.strip():
            raise DatoInvalido("El nombre debe ser un texto no vacío")
        if not isinstance(fabricante, str) or not fabricante.strip():
            raise DatoInvalido("El fabricante debe ser un texto no vacío")

        self._id = id_disp.strip()
        self._nombre = nombre.strip()
        self._fabricante = fabricante.strip()

    @property
    def id(self) -> str:  # pragma: no cover - acceso simple
        return self._id

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise DatoInvalido("El nombre debe ser un texto no vacío")
        self._nombre = valor.strip()

    @property
    def fabricante(self) -> str:
        return self._fabricante

    @fabricante.setter
    def fabricante(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise DatoInvalido("El fabricante debe ser un texto no vacío")
        self._fabricante = valor.strip()

    def __str__(self) -> str:
        return f"[{self.tipo()}] {self._nombre} (id={self._id}, fabricante={self._fabricante})"

    @abstractmethod
    def tipo(self) -> str:
        """Devuelve el tipo de dispositivo."""
        raise NotImplementedError
