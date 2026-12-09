# Registro de cambios

Todas las modificaciones relevantes del proyecto se documentan en este
archivo. El formato sigue las recomendaciones de
[Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/) y el proyecto
utiliza [Versionado Semantico](https://semver.org/lang/es/).

## [Sin publicar]

### Agregado

- Documentacion de las funcionalidades principales en
  `docs/FUNCIONALIDADES.md`.
- Seccion de ejecucion y pruebas en el `README.md`.

### Corregido

- Comando de inicializacion de la base de datos en la documentacion de
  `manage.py` (`init_db` -> `initdb`).

## [v1.0.0] - 2026-12-08

### Agregado

- Version inicial de Flaskr basada en el tutorial oficial de Flask.
- Inicio y cierre de sesion de usuarios.
- Listado y publicacion de entradas del blog.
- Inicializacion de la base de datos SQLite mediante `flask initdb`.
- Pruebas automatizadas del proyecto.

### Notas

- Credenciales por defecto: usuario `admin`, contrasena `default`.
