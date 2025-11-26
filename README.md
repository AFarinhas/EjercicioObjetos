# Sistema de Domótica en Python

Aplicación modular que simula un hub de hogar inteligente capaz de gestionar sensores de temperatura, bombillas y cerraduras. El proyecto demuestra principios de Programación Orientada a Objetos (POO), uso de Protocols para capacidades polimórficas y manejo de excepciones de dominio.

## Estructura del proyecto
- `domotica/common.py`: Excepciones de dominio y utilidades de validación.
- `domotica/interfaces.py`: Protocols que describen capacidades (`Medible`, `Conmutable`, `Actualizable`).
- `domotica/base.py`: Clase abstracta `Dispositivo` con atributos comunes y validaciones.
- `domotica/dispositivos.py`: Implementaciones concretas (`SensorTemperatura`, `BombillaInteligente`, `CerraduraInteligente`).
- `domotica/hub.py`: Clase `Hub` que registra dispositivos, ejecuta operaciones polimórficas y genera estadísticas.
- `main.py`: Script de demostración que recorre validaciones, registro, operaciones y manejo de errores controlados.

## Ejecución de la demo
Desde la raíz del repositorio:

```bash
python main.py
```

La salida muestra el alta de dispositivos, las capacidades detectadas, las operaciones masivas y ejemplos de validaciones y errores controlados.

## UML por clase
Los diagramas UML simplificados usan la notación `+` (público), `#` (protegido) y omiten métodos especiales si no aportan al modelo.

### domotica/common.py

```
+-------------------+
|      Utils        |
+-------------------+
| <<static>> validar_id(texto: str) -> bool |
| <<static>> fabricar_id(prefijo: str, n: int) -> str |
| <<static>> validar_version(version: str) -> bool |
+-------------------+

+--------------+        +------------+        +-------------+
| DatoInvalido |        | Duplicado  |        | NoEncontrado|
+--------------+        +------------+        +-------------+
| ValueError   |        | Exception  |        | Exception   |
+--------------+        +------------+        +-------------+
```

### domotica/base.py

```
+--------------------------------------+
|        <<abstract>> Dispositivo      |
+--------------------------------------+
| # _id: str                           |
| # _nombre: str                       |
| # _fabricante: str                   |
+--------------------------------------+
| + __init__(id_disp, nombre, fabricante) |
| + id: str {property}                 |
| + nombre: str {property/setter}      |
| + fabricante: str {property/setter}  |
| + tipo() -> str {abstract}           |
| + __str__() -> str                   |
+--------------------------------------+
```

### domotica/dispositivos.py

```
+-----------------------------------------+
|           SensorTemperatura             |
+-----------------------------------------+
| # _celsius: float                       |
+-----------------------------------------+
| + __init__(id_disp, nombre, fabricante, celsius) |
| + leer_valor() -> float                 |
| + calibrar(offset: float) -> float      |
| + tipo() -> str                         |
+-----------------------------------------+

+------------------------------------------------+
|              BombillaInteligente               |
+------------------------------------------------+
| # _brillo: int                                 |
| # _encendida: bool                             |
| # _firmware_version: str                       |
+------------------------------------------------+
| + __init__(id_disp, nombre, fabricante, brillo, encendida=False) |
| + brillo: int {property/setter}                |
| + encendida: bool {property}                   |
| + encender() -> None                           |
| + apagar() -> None                             |
| + actualizar_firmware(version: str) -> None    |
| + tipo() -> str                                |
+------------------------------------------------+

+-----------------------------------------------+
|            CerraduraInteligente               |
+-----------------------------------------------+
| # _bloqueada: bool                            |
+-----------------------------------------------+
| + __init__(id_disp, nombre, fabricante, bloqueada=True) |
| + bloqueada: bool {property}                  |
| + bloquear() -> None                          |
| + desbloquear() -> None                       |
| + encender() -> None                          |
| + apagar() -> None                            |
| + tipo() -> str                               |
+-----------------------------------------------+
```

### domotica/interfaces.py

```
+-------------------+
|     Medible       |
+-------------------+
| + leer_valor() -> float |
+-------------------+

+-------------------+
|    Conmutable     |
+-------------------+
| + encender() -> None |
| + apagar() -> None   |
+-------------------+

+-----------------------+
|     Actualizable      |
+-----------------------+
| + actualizar_firmware(version: str) -> None |
+-----------------------+
```

### domotica/hub.py

```
+----------------------------------------+
|                 Hub                    |
+----------------------------------------+
| # _dispositivos: dict[str, Dispositivo]|
+----------------------------------------+
| + __init__()                           |
| + registrar(disp: Dispositivo) -> None |
| + listar() -> list[Dispositivo]        |
| + obtener(id_disp: str) -> Dispositivo |
| + operar_todos() -> list[str]          |
| + estadisticas() -> dict[str, int]     |
| + __iter__() -> Iterable[Dispositivo]  |
+----------------------------------------+
```

### main.py

```
+------------------+
|       Demo       |
+------------------+
| # hub: Hub       |
+------------------+
| + __init__()                     |
| + crear_dispositivos() -> None   |
| + _instanciar(info: dict) -> obj |
| + listar_dispositivos() -> None  |
| + mostrar_capacidades() -> None  |
| + operar_polimorficamente() -> None |
| + acciones_especificas() -> None |
| + mostrar_estadisticas() -> None |
| + pruebas_error() -> None        |
| + run() -> None                  |
+------------------+

+--------------+
|    main      |
+--------------+
| + main() -> None |
+--------------+
```

