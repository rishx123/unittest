import unittest
from app import app
from models import tasks

class TestAPI(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()
        tasks.clear()

    def test_create_task(self):
        response = self.client.post("/tasks", json={"title": "Test Task"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("title", response.json)

    def test_get_tasks(self):
        self.client.post("/tasks", json={"title": "Task 1"})
        response = self.client.get("/tasks")
        self.assertEqual(len(response.json), 1)

    def test_delete_task(self):
        self.client.post("/tasks", json={"title": "Task 1"})
        response = self.client.delete("/tasks/1")
        self.assertEqual(response.status_code, 200)