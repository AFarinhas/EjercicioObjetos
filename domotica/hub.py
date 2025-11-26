"""Componente central que gestiona el registro de dispositivos."""
from __future__ import annotations

from typing import Dict, Iterable, List

from .base import Dispositivo
from .common import Duplicado, NoEncontrado
from .interfaces import Medible, Conmutable


class Hub:
    """Centro de control de dispositivos domóticos."""

    def __init__(self) -> None:
        self._dispositivos: Dict[str, Dispositivo] = {}

    def registrar(self, disp: Dispositivo) -> None:
        """Registra un dispositivo asegurando unicidad por ``id``."""

        if disp.id in self._dispositivos:
            raise Duplicado(f"El ID '{disp.id}' ya existe")
        self._dispositivos[disp.id] = disp

    def listar(self) -> List[Dispositivo]:
        """Devuelve la lista de dispositivos registrados."""

        return list(self._dispositivos.values())

    def obtener(self, id_disp: str) -> Dispositivo:
        """Obtiene un dispositivo por id o lanza :class:`NoEncontrado`."""

        if id_disp not in self._dispositivos:
            raise NoEncontrado(f"No existe el dispositivo '{id_disp}'")
        return self._dispositivos[id_disp]

    def operar_todos(self) -> List[str]:
        """Ejecuta operaciones polimórficas sobre todos los dispositivos.

        - Si el dispositivo es ``Medible`` se añade su lectura.
        - Si es ``Conmutable`` se alterna su estado (encender/apagar).
        """

        resultados: List[str] = []
        for disp in self._dispositivos.values():
            if isinstance(disp, Medible):
                lectura = disp.leer_valor()
                resultados.append(f"{disp.id} → lectura = {lectura:.2f} ºC")
            if isinstance(disp, Conmutable):
                disp.encender()
                disp.apagar()
                resultados.append(f"{disp.id} → conmutado correctamente")
        return resultados

    def estadisticas(self) -> Dict[str, int]:
        """Cuenta cuántos dispositivos hay por cada tipo."""

        resumen: Dict[str, int] = {}
        for disp in self._dispositivos.values():
            resumen[disp.tipo()] = resumen.get(disp.tipo(), 0) + 1
        return resumen

    def __iter__(self) -> Iterable[Dispositivo]:  # pragma: no cover - conveniencia
        return iter(self._dispositivos.values())
