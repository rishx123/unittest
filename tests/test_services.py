import unittest
from unittest.mock import patch
import services
from models import tasks


class TestServices(unittest.TestCase):

    def setUp(self):
        tasks.clear()   # reset before each test

    def test_create_task(self):
        task = services.create_task("Learn Testing")
        self.assertEqual(task["title"], "Learn Testing")
        self.assertEqual(len(tasks), 1)

    def test_get_task(self):
        services.create_task("Task 1")
        task = services.get_task(1)
        self.assertIsNotNone(task)

    def test_delete_task(self):
        services.create_task("Task 1")
        services.delete_task(1)
        self.assertEqual(len(tasks), 0)

    # 🔥 NEW: Mocking test
    @patch('services.send_notification')
    def test_create_task_with_mock(self, mock_notify):
        task = services.create_task("Mock Task")

        # Check if mock was called
        mock_notify.assert_called_once_with("Mock Task")

        # Check actual logic still works
        self.assertEqual(task["title"], "Mock Task")
        self.assertEqual(len(tasks), 1)
        
    def test_invalid_id(self):
        with self.assertRaises(ValueError):
            services.get_task(-1)