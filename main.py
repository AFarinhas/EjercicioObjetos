"""Programa de demostración para el sistema de domótica."""
from __future__ import annotations

from domotica import (
    Actualizable,
    BombillaInteligente,
    CerraduraInteligente,
    Conmutable,
    Hub,
    Medible,
    SensorTemperatura,
    Utils,
    DatoInvalido,
    Duplicado,
    NoEncontrado,
)


class Demo:
    def __init__(self) -> None:
        self.hub = Hub()

    def crear_dispositivos(self) -> None:
        print("Creando Hub… OK")
        definiciones = [
            {
                "id": "S001",
                "tipo": "sensor",
                "nombre": "Sensor Cocina",
                "fabricante": "Acme",
                "celsius": 22.5,
            },
            {
                "id": "B001",
                "tipo": "bombilla",
                "nombre": "Bombilla Salón",
                "fabricante": "Lumen",
                "brillo": 80,
            },
            {
                "id": "C001",
                "tipo": "cerradura",
                "nombre": "Puerta Principal",
                "fabricante": "SafeCo",
                "bloqueada": True,
            },
            {
                "id": "S002",
                "tipo": "sensor",
                "nombre": "Sensor Dormitorio",
                "fabricante": "Acme",
                "celsius": 19.3,
            },
            {
                "id": "B002",
                "tipo": "bombilla",
                "nombre": "Bombilla Pasillo",
                "fabricante": "Lumen",
                "brillo": 50,
            },
            {
                "id": "001",
                "tipo": "bombilla",
                "nombre": "ID inválido",
                "fabricante": "Error",
                "brillo": 10,
            },
            {
                "id": "B001",
                "tipo": "bombilla",
                "nombre": "Bombilla Duplicada",
                "fabricante": "Lumen",
                "brillo": 30,
            },
        ]

        print("Validando e instanciando:")
        for info in definiciones:
            ident = info["id"]
            if not Utils.validar_id(ident):
                print(f"ERROR: id \"{ident}\" inválido → se omite")
                continue

            try:
                dispositivo = self._instanciar(info)
            except DatoInvalido as err:
                print(f"ERROR: datos inválidos para {ident} → {err}")
                continue

            try:
                self.hub.registrar(dispositivo)
            except Duplicado as err:
                print(f"ERROR: {err}")
                continue
            print(f"OK: {dispositivo}")

        print(f"Registro en Hub completado: {len(self.hub.listar())} dispositivos.\n")

    def _instanciar(self, info: dict) -> object:
        tipo = info.get("tipo", "").lower()
        if tipo == "sensor":
            return SensorTemperatura(
                info["id"], info["nombre"], info["fabricante"], info["celsius"]
            )
        if tipo == "bombilla":
            return BombillaInteligente(
                info["id"], info["nombre"], info["fabricante"], info["brillo"]
            )
        if tipo == "cerradura":
            return CerraduraInteligente(
                info["id"], info["nombre"], info["fabricante"], info.get("bloqueada", True)
            )
        raise DatoInvalido(f"Tipo de dispositivo desconocido: {tipo}")

    def listar_dispositivos(self) -> None:
        print("Listado de dispositivos:\n")
        for disp in self.hub.listar():
            print(disp)
        print()

    def mostrar_capacidades(self) -> None:
        print("Capacidades detectadas:\n")
        for disp in self.hub.listar():
            capacidades = []
            if isinstance(disp, Medible):
                capacidades.append("Medible")
            if isinstance(disp, Actualizable):
                capacidades.append("Actualizable")
            if isinstance(disp, Conmutable):
                capacidades.append("Conmutable")
            resumen = ", ".join(capacidades) if capacidades else "Ninguna"
            print(f"{disp.id} → {resumen}")
        print()

    def operar_polimorficamente(self) -> None:
        print("Operar todos (polimorfismo):\n")
        for resultado in self.hub.operar_todos():
            print(resultado)
        print()

    def acciones_especificas(self) -> None:
        sensores = [d for d in self.hub.listar() if isinstance(d, SensorTemperatura)]
        bombillas = [d for d in self.hub.listar() if isinstance(d, BombillaInteligente)]
        cerraduras = [d for d in self.hub.listar() if isinstance(d, CerraduraInteligente)]

        if sensores:
            sensor = sensores[0]
            lectura = sensor.leer_valor()
            nueva = sensor.calibrar(0.7)
            print(
                f"Calibrar {sensor.id} con offset +0.70 → lectura previa = {lectura:.2f} ºC, nueva = {nueva:.2f} ºC"
            )

        if bombillas:
            bombilla = bombillas[0]
            brillo_previo = bombilla.brillo
            bombilla.brillo = 90
            print(
                f"{bombilla.id}: brillo previo = {brillo_previo} → brillo nuevo = {bombilla.brillo}"
            )
            try:
                bombilla.actualizar_firmware("1.2.3")
                print(f"{bombilla.id}: actualizar_firmware('1.2.3') → OK")
            except DatoInvalido as err:
                print(f"{bombilla.id}: actualización fallida → {err}")

        if len(bombillas) > 1:
            bombilla2 = bombillas[1]
            try:
                bombilla2.actualizar_firmware("1.0")
            except DatoInvalido as err:
                print(f"{bombilla2.id}: actualización fallida → {err}")

        if cerraduras:
            cerradura = cerraduras[0]
            cerradura.bloquear()
            estado = "bloqueada" if cerradura.bloqueada else "desbloqueada"
            print(f"{cerradura.id}: estado inicial → {estado}")
            cerradura.desbloquear()
            cerradura.bloquear()
            print(f"{cerradura.id}: conmutada desbloquear() y bloquear() correctamente")
        print()

    def mostrar_estadisticas(self) -> None:
        print("Estadísticas por tipo:\n")
        estad = self.hub.estadisticas()
        for tipo, cantidad in estad.items():
            print(f"{tipo}: {cantidad}")
        print(f"Total dispositivos: {len(self.hub.listar())}\n")

        medibles = sum(1 for d in self.hub.listar() if isinstance(d, Medible))
        conmutables = sum(1 for d in self.hub.listar() if isinstance(d, Conmutable))
        actualizables = sum(1 for d in self.hub.listar() if isinstance(d, Actualizable))
        print("Resumen de capacidades:")
        print(f"Medibles: {medibles}")
        print(f"Conmutables: {conmutables}")
        print(f"Actualizables: {actualizables}\n")

    def pruebas_error(self) -> None:
        print("Pruebas de errores controlados:\n")
        try:
            self.hub.registrar(BombillaInteligente("B001", "Duplicada", "Test", 10))
        except Duplicado as err:
            print(f"Registrar de nuevo B001 → ERROR: {err}")

        print(f"Validar id \"A_01\" → {Utils.validar_id('A_01')} (carácter '_' no permitido)")

        bombillas = [d for d in self.hub.listar() if isinstance(d, BombillaInteligente)]
        if bombillas:
            try:
                bombilla = bombillas[0]
                bombilla.actualizar_firmware("v1.2.3")
            except DatoInvalido as err:
                print(f"Actualizar firmware {bombilla.id} a \"v1.2.3\" → ERROR: {err}")

        try:
            self.hub.obtener("X999")
        except NoEncontrado as err:
            print(f"Obtener \"X999\" → ERROR: {err}")
        print()

    def run(self) -> None:
        print("=== DEMO DOMÓTICA — INICIO ===\n")
        self.crear_dispositivos()
        self.listar_dispositivos()
        self.mostrar_capacidades()
        self.operar_polimorficamente()
        self.acciones_especificas()
        self.mostrar_estadisticas()
        self.pruebas_error()
        print("=== DEMO DOMÓTICA — FIN ===")


def main() -> None:
    demo = Demo()
    demo.run()


if __name__ == "__main__":
    main()
