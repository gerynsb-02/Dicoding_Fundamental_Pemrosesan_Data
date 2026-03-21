import unittest
from unittest.mock import patch
from request_user import get_user_data

class TestUserData(unittest.TestCase):

    @patch('requests.get')
    def test_get_user_data_success(self, mock_get):
        mock_response = unittest.mock.Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'id' : 1, 'name' : 'John Doe'}


        mock_get.return_value = mock_response

        user_data = get_user_data(1)


        self.assertIsNotNone(user_data)
        self.assertEqual(user_data['id'], 1)
        self.assertEqual(user_data['name'], 'John Doe')

    @patch('requests.get')
    def test_get_user_data_failure(self, mock_get):
        mock_response = unittest.mock.Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        user_data = get_user_data(1)

        self.assertIsNone(user_data)

    
    @patch('requests.get', side_effect=TimeoutError)
    def test_timeout_error(self, mock_get):
        with self.assertRaises(TimeoutError):
            get_user_data(1)


if __name__ == '__main__':
    unittest.main()