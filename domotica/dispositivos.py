"""Implementaciones concretas de dispositivos del sistema."""
from __future__ import annotations

from .base import Dispositivo
from .common import DatoInvalido, Utils


class SensorTemperatura(Dispositivo):
    """Sensor que proporciona lectura en grados Celsius."""

    def __init__(self, id_disp: str, nombre: str, fabricante: str, celsius: float) -> None:
        super().__init__(id_disp, nombre, fabricante)
        if not isinstance(celsius, (int, float)):
            raise DatoInvalido("La temperatura inicial debe ser numérica")
        self._celsius = float(celsius)

    def leer_valor(self) -> float:
        return self._celsius

    def calibrar(self, offset: float) -> float:
        if not isinstance(offset, (int, float)):
            raise DatoInvalido("El offset debe ser numérico")
        self._celsius += float(offset)
        return self._celsius

    def tipo(self) -> str:
        return "SensorTemperatura"

    def __str__(self) -> str:
        return f"{super().__str__()} | {self._celsius:.2f} ºC"


class BombillaInteligente(Dispositivo):
    """Bombilla que puede conmutarse y actualizarse."""

    def __init__(self, id_disp: str, nombre: str, fabricante: str, brillo: int, encendida: bool = False) -> None:
        super().__init__(id_disp, nombre, fabricante)
        self._encendida = bool(encendida)
        self.brillo = brillo
        self._firmware_version = "1.0.0"

    @property
    def brillo(self) -> int:
        return self._brillo

    @brillo.setter
    def brillo(self, valor: int) -> None:
        if not isinstance(valor, int) or not 0 <= valor <= 100:
            raise DatoInvalido("El brillo debe ser un entero entre 0 y 100")
        self._brillo = valor

    @property
    def encendida(self) -> bool:
        return self._encendida

    def encender(self) -> None:
        self._encendida = True

    def apagar(self) -> None:
        self._encendida = False

    def actualizar_firmware(self, version: str) -> None:
        if not Utils.validar_version(version):
            raise DatoInvalido("versión inválida (formato esperado X.Y.Z)")
        self._firmware_version = version

    def tipo(self) -> str:
        return "BombillaInteligente"

    def __str__(self) -> str:
        estado = "encendida" if self._encendida else "apagada"
        return f"{super().__str__()} | brillo={self._brillo} | {estado} | fw={self._firmware_version}"


class CerraduraInteligente(Dispositivo):
    """Cerradura que puede bloquearse o desbloquearse."""

    def __init__(self, id_disp: str, nombre: str, fabricante: str, bloqueada: bool = True) -> None:
        super().__init__(id_disp, nombre, fabricante)
        self._bloqueada = bool(bloqueada)

    @property
    def bloqueada(self) -> bool:
        return self._bloqueada

    def bloquear(self) -> None:
        self._bloqueada = True

    def desbloquear(self) -> None:
        self._bloqueada = False

    def encender(self) -> None:
        """Alias para ``bloquear`` para cumplir con :class:`Conmutable`."""

        self.bloquear()

    def apagar(self) -> None:
        """Alias para ``desbloquear`` para cumplir con :class:`Conmutable`."""

        self.desbloquear()

    def tipo(self) -> str:
        return "CerraduraInteligente"

    def __str__(self) -> str:
        estado = "bloqueada" if self._bloqueada else "desbloqueada"
        return f"{super().__str__()} | {estado}"
