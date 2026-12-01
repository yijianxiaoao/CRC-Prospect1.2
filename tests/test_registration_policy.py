from __future__ import annotations

import unittest
from unittest.mock import patch

from app import create_app
from app.auth import routes as auth_routes
from app.auth import security
from app.service import audit


class _EmptyQuery:
    def filter_by(self, **_kwargs):
        return self

    def first(self):
        return None


class _FakeSession:
    def __init__(self):
        self.added = []

    def query(self, *_args):
        return _EmptyQuery()

    def add(self, user):
        self.added.append(user)

    def commit(self):
        return None

    def rollback(self):
        return None

    def close(self):
        return None


class RegistrationPolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = create_app()
        cls.app.config.update(TESTING=True)

    def _register(self, requires_approval: bool):
        fake_session = _FakeSession()
        client = self.app.test_client()
        login_page = client.get('/login')
        self.assertEqual(login_page.status_code, 200)
        with client.session_transaction() as sess:
            csrf_token = sess.get('_csrf_token')

        with (
            patch.object(auth_routes.config, 'REGISTRATION_REQUIRES_APPROVAL', requires_approval),
            patch.object(auth_routes, 'Session', return_value=fake_session),
            patch.object(security, 'registration_allowed', return_value=(True, 0)),
            patch.object(security, 'record_registration'),
            patch.object(audit, 'log_action'),
        ):
            response = client.post(
                '/register',
                data={
                    'username': 'policy_test_user',
                    'nickname': 'Policy Test',
                    'password': 'StrongPass9!',
                    'password2': 'StrongPass9!',
                    '_csrf_token': csrf_token,
                },
                headers={'Accept': 'application/json'},
            )
        return response, fake_session.added

    def test_default_policy_activates_new_registration(self):
        response, users = self._register(requires_approval=False)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.get_json()['ok'])
        self.assertEqual(len(users), 1)
        self.assertEqual(users[0].status, 'active')
        self.assertEqual(users[0].approved_by, 'registration-policy')

    def test_optional_approval_policy_keeps_pending_status(self):
        response, users = self._register(requires_approval=True)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.get_json()['ok'])
        self.assertEqual(len(users), 1)
        self.assertEqual(users[0].status, 'pending')


if __name__ == '__main__':
    unittest.main()
