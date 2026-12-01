from __future__ import annotations

import unittest

from app import create_app


class LoginCsrfRecoveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = create_app()
        cls.app.config.update(TESTING=True)

    def setUp(self):
        self.client = self.app.test_client()

    def test_csrf_token_can_be_refreshed_after_session_loss(self):
        response = self.client.get('/login')
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn('/api/csrf-token', html)
        self.assertIn('submitWithCsrf', html)

        with self.client.session_transaction() as sess:
            stale_token = sess.get('_csrf_token')
        self.assertTrue(stale_token)

        # Simulate an expired/rotated browser session while the login page
        # still contains the previous token.
        with self.client.session_transaction() as sess:
            sess.clear()

        response = self.client.post(
            '/login',
            data={
                'username': '',
                'password': '',
                '_csrf_token': stale_token,
            },
            headers={'Accept': 'application/json'},
        )
        self.assertEqual(response.status_code, 400)
        payload = response.get_json()
        self.assertEqual(payload['code'], 'CSRF_INVALID')
        self.assertTrue(payload['retryable'])

        refresh = self.client.get('/api/csrf-token')
        self.assertEqual(refresh.status_code, 200)
        fresh_token = refresh.get_json()['csrf_token']
        self.assertTrue(fresh_token)
        self.assertNotEqual(fresh_token, stale_token)

        retry = self.client.post(
            '/login',
            data={
                'username': '',
                'password': '',
                '_csrf_token': fresh_token,
            },
            headers={'Accept': 'application/json'},
        )
        self.assertEqual(retry.status_code, 200)
        self.assertNotEqual(retry.get_json().get('code'), 'CSRF_INVALID')

    def test_token_refresh_does_not_rotate_valid_token(self):
        self.client.get('/login')
        with self.client.session_transaction() as sess:
            original = sess.get('_csrf_token')

        response = self.client.get('/api/csrf-token')
        self.assertEqual(response.status_code, 200)
        returned = response.get_json()['csrf_token']

        with self.client.session_transaction() as sess:
            current = sess.get('_csrf_token')
        self.assertEqual(original, returned)
        self.assertEqual(original, current)


if __name__ == '__main__':
    unittest.main()
