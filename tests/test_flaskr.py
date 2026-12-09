import os
import flaskr
import unittest
import tempfile


class FlaskrTestCase(unittest.TestCase):
    def setUp(self):
        self.db_fd, flaskr.app.config['DATABASE'] = tempfile.mkstemp()
        flaskr.app.testing = True
        self.app = flaskr.app.test_client()
        with flaskr.app.app_context():
            flaskr.init_db()

    def tearDown(self):
        os.close(self.db_fd)
        os.unlink(flaskr.app.config['DATABASE'])

    def test_empty_db(self):
        rv = self.app.get('/')
        assert b'No entries here so far' in rv.data

    def test_login_logout(self):
        rv = self.login('admin', 'default')
        assert b'You were logged in' in rv.data
        rv = self.logout()
        assert b'You were logged out' in rv.data
        rv = self.login('adminx', 'default')
        assert b'Invalid username' in rv.data
        rv = self.login('admin', 'defaultx')
        assert b'Invalid password' in rv.data

    def test_login_required_to_add_entry(self):
        rv = self.app.post('/add', data=dict(
            title='Unauthorized',
            text='This entry should not be created'
        ))
        assert rv.status_code == 401

    def test_login_with_wrong_username(self):
        rv = self.login('wrong-user', 'default')
        assert b'Invalid username' in rv.data

    def test_login_with_wrong_password(self):
        rv = self.login('admin', 'wrong-password')
        assert b'Invalid password' in rv.data

    def test_logout_removes_session(self):
        self.login('admin', 'default')
        rv = self.logout()
        assert b'You were logged out' in rv.data
        # Despues de cerrar sesion el formulario de publicacion no aparece.
        rv = self.app.get('/')
        assert b'add-entry' not in rv.data

    def test_messages(self):
        self.login('admin', 'default')
        rv = self.app.post('/add', data=dict(
            title='<Hello>',
            text='<strong>HTML</strong> allowed here'
        ), follow_redirects=True)
        assert b'No entries here so far' not in rv.data
        assert b'&lt;Hello&gt;' in rv.data
        assert b'<strong>HTML</strong> allowed here' in rv.data

    def login(self, username, password):
        return self.app.post('/login', data=dict(
            username=username,
            password=password
        ), follow_redirects=True)

    def logout(self):
        return self.app.get('/logout', follow_redirects=True)

if __name__ == '__main__':
    unittest.main()
