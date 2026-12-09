# Flask  Official Tutorial

Flaskr, from the official tutorial of Flask documentation.
 
Unlike the example found in Flask sources, it does not
make use of Blueprint that are not introduced in the tutorial).

http://flask.pocoo.org/docs/0.12/tutorial/folders/#tutorial-folders

Like the tutorial, user name is `admin` and password is `default`.

# Ejecucion de la aplicacion

## Requisitos

- Python 3.8 o superior.
- Las dependencias declaradas en `requirements.txt`.

## Preparacion del entorno

Crea y activa un entorno virtual, e instala el proyecto en modo editable:

```text
python -m venv env
env\Scripts\activate.bat
pip install --editable .
```

En Linux o macOS el entorno se activa con:

```text
source env/bin/activate
```

## Inicializacion de la base de datos

Antes de iniciar el servidor por primera vez, crea la base de datos:

```text
flask initdb
```

> Nota: el comando correcto es `initdb` (sin guion bajo). Si usas el script
> `manage.py`, ejecuta `manage.py initdb`.

## Inicio del servidor en modo desarrollo

```text
set FLASK_APP=flaskr
set FLASK_DEBUG=true
flask run
```

En Linux o macOS:

```text
export FLASK_APP=flaskr
export FLASK_DEBUG=true
flask run
```

La aplicacion estara disponible en <http://127.0.0.1:5000/>.

## Ejecucion desde un IDE

El script `manage.py` envuelve la CLI de Flask y configura automaticamente las
variables de entorno `FLASK_APP` y `FLASK_DEBUG`.

Por ejemplo, en PyCharm:

- `Script`: ruta completa del archivo `manage.py`.
- `Script parameters`: `run` para iniciar el servidor o `initdb` para
  inicializar la base de datos.

## Ejecucion de las pruebas

```text
pytest
```

## Modo produccion

Consulta <http://flask.pocoo.org/docs/0.12/deploying/#deployment>.
