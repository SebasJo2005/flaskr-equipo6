import os
import sqlite3
from flask import Flask, request, session, g, redirect, url_for, abort, \
    render_template, flash

app = Flask(__name__)  # create the application instance :)
app.config.from_object(__name__)  # load config from this file , flaskr.py

# Load default config and override config from an environment variable
# TODO use for db path http://flask.pocoo.org/docs/0.12/config/#instance-folders
app.config.update(dict(
    DATABASE=os.path.join(app.root_path, 'flaskr.db'),
    SECRET_KEY='development key',
    USERNAME='admin',
    PASSWORD='default123'
))

# Longitud minima requerida para las contrasenas (SC-01).
MIN_PASSWORD_LENGTH = 8

# FLASKR_SETTINGS points to a config file
app.config.from_envvar('FLASKR_SETTINGS', silent=True)


def validate_password(password):
    """Comprueba que la contrasena cumpla la longitud minima requerida."""
    return bool(password) and len(password) >= MIN_PASSWORD_LENGTH


def init_db():
    db = get_db()
    with app.open_resource('schema.sql', mode='r') as f:
        db.cursor().executescript(f.read())
    db.commit()


@app.cli.command('initdb')
def initdb_command():
    """Initializes the database."""
    init_db()
    print('Initialized the database.')


def connect_db():
    """Connects to the specific database."""
    rv = sqlite3.connect(app.config['DATABASE'])
    rv.row_factory = sqlite3.Row
    return rv


def get_db():
    """Opens a new database connection if there is none yet for the
    current application context.
    """
    if not hasattr(g, 'sqlite_db'):
        g.sqlite_db = connect_db()
    return g.sqlite_db


@app.teardown_appcontext
def close_db(error):
    """Closes the database again at the end of the request."""
    if hasattr(g, 'sqlite_db'):
        g.sqlite_db.close()


@app.route('/')
def show_entries():
    db = get_db()
    cur = db.execute('SELECT title, text FROM entries ORDER BY id DESC')
    entries = cur.fetchall()
    return render_template('show_entries.html', entries=entries)


@app.route('/add', methods=['POST'])
def add_entry():
    """Registra una nueva entrada del blog para un usuario autenticado."""
    if not session.get('logged_in'):
        abort(401)

    title = request.form.get('title', '').strip()
    text = request.form.get('text', '').strip()

    # No se permiten entradas vacias.
    if not title or not text:
        flash('Title and text are required')
        return redirect(url_for('show_entries'))

    db = get_db()
    db.execute('INSERT INTO entries (title, text) VALUES (?, ?)',
               [title, text])
    db.commit()
    flash('New entry was successfully posted')
    return redirect(url_for('show_entries'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    """Valida las credenciales del usuario y crea la sesion."""
    error = None
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')

        # Se valida primero que los campos obligatorios esten presentes.
        if not username:
            error = 'Username is required'
        elif not password:
            error = 'Password is required'
        elif username != app.config['USERNAME']:
            error = 'Invalid username'
        elif not validate_password(password):
            error = 'Password must be at least {} characters long'.format(
                MIN_PASSWORD_LENGTH)
        elif password != app.config['PASSWORD']:
            error = 'Invalid password'
        else:
            session['logged_in'] = True
            flash('You were logged in')
            return redirect(url_for('show_entries'))
    return render_template('login.html', error=error)


@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    flash('You were logged out')
    return redirect(url_for('show_entries'))
