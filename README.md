# Flaskr - Equipo 6

Aplicacion web de blog minimalista construida con **Flask**, basada en el
tutorial oficial de la documentacion de Flask. Permite iniciar sesion,
publicar entradas y visualizar las entradas publicadas.

A diferencia del ejemplo incluido en el codigo fuente de Flask, esta version
no utiliza *Blueprints*, ya que dicho concepto no se introduce en el tutorial.

Documentacion oficial de referencia:
<http://flask.pocoo.org/docs/0.12/tutorial/folders/#tutorial-folders>

## Descripcion del proyecto

Flaskr es una aplicacion de ejemplo que demuestra el uso de los componentes
principales de Flask:

- Enrutamiento mediante decoradores (`@app.route`).
- Plantillas Jinja2 para la capa de presentacion.
- Sesiones y mensajes flash para la autenticacion.
- Acceso a una base de datos SQLite mediante `sqlite3`.
- Comandos personalizados de la CLI de Flask (`flask initdb`).

## Funcionalidades

| Funcionalidad | Descripcion |
| --- | --- |
| Inicio de sesion | Autentica al usuario con las credenciales configuradas. |
| Cierre de sesion | Elimina la sesion activa del usuario. |
| Listado de entradas | Muestra las entradas del blog en orden descendente. |
| Publicacion de entradas | Permite agregar una entrada con titulo y texto. |
| Inicializacion de BD | Crea el esquema de la base de datos SQLite. |

Las credenciales por defecto son usuario `admin` y contrasena `default123`.
Por seguridad, la aplicacion exige una contrasena de al menos **8 caracteres**
(SC-01, version v1.0.1).

## Estructura del repositorio

```text
flaskr-equipo6/
|-- flaskr/
|   |-- __init__.py        # Expone la aplicacion y la inicializacion de la BD
|   |-- flaskr.py          # Logica principal de la aplicacion
|   |-- schema.sql         # Esquema de la base de datos
|   |-- static/            # Hojas de estilo
|   `-- templates/         # Plantillas Jinja2
|-- tests/
|   `-- test_flaskr.py     # Pruebas automatizadas
|-- manage.py              # Envoltorio de la CLI de Flask para IDEs
|-- requirements.txt       # Dependencias del proyecto
`-- setup.py               # Empaquetado e instalacion del proyecto
```

## Instalacion

### Requisitos previos

- Python 3.8 o superior.
- `pip` actualizado.

### Pasos

1. Clona el repositorio y accede a la carpeta del proyecto:

   ```text
   git clone https://github.com/SebasJo2005/flaskr-equipo6.git
   cd flaskr-equipo6
   ```

2. Crea y activa un entorno virtual:

   ```text
   python -m venv env
   env\Scripts\activate.bat
   ```

   En Linux o macOS:

   ```text
   python3 -m venv env
   source env/bin/activate
   ```

3. Instala las dependencias del proyecto:

   ```text
   pip install --editable .
   ```

   Si solo necesitas las dependencias declaradas:

   ```text
   pip install -r requirements.txt
   ```

4. Inicializa la base de datos:

   ```text
   flask initdb
   ```

5. Ejecuta la aplicacion:

   ```text
   flask run
   ```

   La aplicacion estara disponible en <http://127.0.0.1:5000/>.

### Ejecucion de las pruebas

```text
pytest
```

## Tecnologias utilizadas

- Python 3
- Flask
- SQLite
- pytest (pruebas)

## Licencia

Consulta el archivo [LICENSE](LICENSE) para mas informacion.
