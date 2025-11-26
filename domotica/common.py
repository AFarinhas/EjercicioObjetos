"""Utilidades y excepciones comunes para el sistema de domótica."""
from __future__ import annotations

import re
from dataclasses import dataclass


class DatoInvalido(ValueError):
    """Un dato no cumple las reglas de negocio o formato."""


class Duplicado(Exception):
    """Se intenta registrar un elemento con un identificador existente."""


class NoEncontrado(Exception):
    """El elemento solicitado no existe en el registro."""


@dataclass(frozen=True)
class Utils:
    """Colección de utilidades estáticas para validaciones y generación de IDs."""

    @staticmethod
    def validar_id(texto: str) -> bool:
        """Comprueba que un identificador cumpla las reglas de formato.

        Reglas:
        - Debe ser ``str`` y no estar vacío tras ``strip``.
        - Debe comenzar por una letra.
        - El resto de caracteres han de ser alfanuméricos o guiones.
        - No se permiten espacios.
        """

        if not isinstance(texto, str):
            return False
        texto = texto.strip()
        if not texto:
            return False
        patron = r"^[A-Za-z][A-Za-z0-9-]*$"
        return bool(re.match(patron, texto))

    @staticmethod
    def fabricar_id(prefijo: str, n: int) -> str:
        """Genera un identificador a partir de un prefijo y un número secuencial.

        :param prefijo: Prefijo textual, se normaliza a mayúsculas.
        :param n: Número entero positivo.
        :raises DatoInvalido: Si el resultado no cumple ``validar_id`` o los datos de entrada son inválidos.
        """

        if not isinstance(prefijo, str) or not prefijo.strip():
            raise DatoInvalido("ID generado inválido: ''")
        if not isinstance(n, int) or n < 1:
            raise DatoInvalido("ID generado inválido: ''")
        id_candidato = f"{prefijo.strip().upper()}{n:03d}"
        if not Utils.validar_id(id_candidato):
            raise DatoInvalido(f"ID generado inválido: '{id_candidato}'")
        return id_candidato

    @staticmethod
    def validar_version(version: str) -> bool:
        """Valida que una versión cumpla el formato ``X.Y.Z`` solo con dígitos."""

        if not isinstance(version, str):
            return False
        version = version.strip()
        if not version:
            return False
        patron = r"^\d+\.\d+\.\d+$"
        return bool(re.match(patron, version))
