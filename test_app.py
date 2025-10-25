import unittest
import app

class FlaskTestCase(unittest.TestCase):

    def setUp(self):
        app.app.testing = True
        self.app = app.app.test_client()

    def test_index_page(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)

    def test_ticket_submission(self):
        response = self.app.post('/submit', data=dict(
            name='John Doe',
            email='john.doe@example.com',
            subject='Test Subject',
            message='Test Message'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Thank you for your submission!', response.data)

    def test_view_tickets(self):
        response = self.app.get('/tickets')
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
