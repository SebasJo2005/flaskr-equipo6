import os
import tempfile
import unittest

import flaskr


class FlaskrTestCase(unittest.TestCase):
    def setUp(self):
        self.db_fd, flaskr.app.config['DATABASE'] = tempfile.mkstemp(
            suffix='.db')
        flaskr.app.testing = True
        self.app = flaskr.app.test_client()
        with flaskr.app.app_context():
            flaskr.init_db()

    def tearDown(self):
        os.close(self.db_fd)
        os.unlink(flaskr.app.config['DATABASE'])

    # Utilidades ---------------------------------------------------------

    def login(self, username, password):
        return self.app.post('/login', data=dict(
            username=username,
            password=password
        ), follow_redirects=True)

    def logout(self):
        return self.app.get('/logout', follow_redirects=True)

    # Pruebas de autenticacion -------------------------------------------

    def test_empty_db(self):
        rv = self.app.get('/')
        self.assertEqual(rv.status_code, 200)
        self.assertIn(b'No entries here so far', rv.data)

    def test_login_logout(self):
        rv = self.login('admin', 'default')
        self.assertEqual(rv.status_code, 200)
        self.assertIn(b'You were logged in', rv.data)

        rv = self.logout()
        self.assertIn(b'You were logged out', rv.data)

        rv = self.login('adminx', 'default')
        self.assertIn(b'Invalid username', rv.data)

        rv = self.login('admin', 'defaultx')
        self.assertIn(b'Invalid password', rv.data)

    def test_login_required_to_add_entry(self):
        rv = self.app.post('/add', data=dict(
            title='Unauthorized',
            text='This entry should not be created'
        ))
        self.assertEqual(rv.status_code, 401)

    def test_login_with_wrong_username(self):
        rv = self.login('wrong-user', 'default')
        self.assertIn(b'Invalid username', rv.data)

    def test_login_with_wrong_password(self):
        rv = self.login('admin', 'wrong-password')
        self.assertIn(b'Invalid password', rv.data)

    def test_logout_removes_session(self):
        self.login('admin', 'default')
        rv = self.logout()
        self.assertIn(b'You were logged out', rv.data)
        # Despues de cerrar sesion el formulario de publicacion no aparece.
        rv = self.app.get('/')
        self.assertNotIn(b'add-entry', rv.data)

    # Pruebas del blog ---------------------------------------------------

    def test_messages(self):
        self.login('admin', 'default')
        rv = self.app.post('/add', data=dict(
            title='<Hello>',
            text='<strong>HTML</strong> allowed here'
        ), follow_redirects=True)
        self.assertEqual(rv.status_code, 200)
        self.assertNotIn(b'No entries here so far', rv.data)
        self.assertIn(b'&lt;Hello&gt;', rv.data)
        self.assertIn(b'<strong>HTML</strong> allowed here', rv.data)

    def test_multiple_entries_are_listed(self):
        self.login('admin', 'default')
        self.app.post('/add', data=dict(
            title='Primera entrada',
            text='Contenido de la primera entrada'
        ), follow_redirects=True)
        self.app.post('/add', data=dict(
            title='Segunda entrada',
            text='Contenido de la segunda entrada'
        ), follow_redirects=True)
        rv = self.app.get('/')
        self.assertIn(b'Primera entrada', rv.data)
        self.assertIn(b'Segunda entrada', rv.data)

    def test_entries_are_sorted_newest_first(self):
        self.login('admin', 'default')
        self.app.post('/add', data=dict(
            title='Antigua', text='Entrada antigua'
        ), follow_redirects=True)
        self.app.post('/add', data=dict(
            title='Reciente', text='Entrada reciente'
        ), follow_redirects=True)
        rv = self.app.get('/')
        # La entrada mas reciente debe aparecer antes que la antigua.
        self.assertLess(rv.data.index(b'Reciente'),
                        rv.data.index(b'Antigua'))

    def test_entry_form_hidden_for_anonymous_users(self):
        rv = self.app.get('/')
        self.assertNotIn(b'add-entry', rv.data)
        self.login('admin', 'default')
        rv = self.app.get('/')
        self.assertIn(b'add-entry', rv.data)


if __name__ == '__main__':
    unittest.main()
