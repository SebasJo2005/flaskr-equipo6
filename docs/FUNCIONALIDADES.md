# Funcionalidades principales de Flaskr

Este documento describe las funcionalidades que ofrece la aplicacion Flaskr y
como se implementan en el codigo.

## 1. Visualizacion de entradas

- **Ruta:** `GET /`
- **Funcion:** `show_entries()` en `flaskr/flaskr.py`
- **Descripcion:** consulta la tabla `entries` y muestra las publicaciones en
  orden descendente (la mas reciente primero). Cuando no existen entradas se
  muestra el mensaje *"No entries here so far"*.
- **Plantilla:** `flaskr/templates/show_entries.html`

## 2. Inicio de sesion

- **Ruta:** `GET|POST /login`
- **Funcion:** `login()` en `flaskr/flaskr.py`
- **Descripcion:** valida el nombre de usuario y la contrasena contra los
  valores configurados en la aplicacion (`USERNAME` y `PASSWORD`). Si las
  credenciales son correctas se marca `session['logged_in']` y se redirige al
  listado de entradas. En caso contrario se muestra un mensaje de error.
- **Plantilla:** `flaskr/templates/login.html`
- **Credenciales por defecto:** usuario `admin`, contrasena `default`.

## 3. Cierre de sesion

- **Ruta:** `GET /logout`
- **Funcion:** `logout()` en `flaskr/flaskr.py`
- **Descripcion:** elimina la clave `logged_in` de la sesion y notifica al
  usuario mediante un mensaje flash.

## 4. Publicacion de entradas

- **Ruta:** `POST /add`
- **Funcion:** `add_entry()` en `flaskr/flaskr.py`
- **Descripcion:** permite a un usuario autenticado crear una entrada con
  titulo y texto. Si el usuario no ha iniciado sesion la peticion se rechaza
  con el codigo HTTP `401`.
- **Seguridad:** el titulo se escapa automaticamente por Jinja2, mientras que
  el texto se renderiza como HTML permitido.

## 5. Inicializacion de la base de datos

- **Comando:** `flask initdb`
- **Funcion:** `init_db()` e `initdb_command()` en `flaskr/flaskr.py`
- **Descripcion:** ejecuta el script `flaskr/schema.sql`, que elimina y vuelve
  a crear la tabla `entries`.

## 6. Gestion de la conexion a la base de datos

- **Funciones:** `connect_db()`, `get_db()` y `close_db()`
- **Descripcion:** abren una conexion SQLite por contexto de aplicacion y la
  cierran automaticamente al finalizar cada peticion.

## 7. Mensajes flash

- **Descripcion:** la aplicacion utiliza `flash()` para comunicar resultados
  al usuario (inicio de sesion, cierre de sesion y publicacion de entradas).
  Los mensajes se muestran en `flaskr/templates/layout.html`.

## 8. Interfaz web

- **Plantillas:** `layout.html`, `login.html` y `show_entries.html`
- **Estilos:** `flaskr/static/style.css`
- **Descripcion:** la barra de navegacion muestra el enlace de inicio o cierre
  de sesion segun el estado del usuario.
