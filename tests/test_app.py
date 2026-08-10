import unittest

from fastapi.testclient import TestClient

from src.app import app


class AuthRoleTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_student_can_register_and_login(self):
        response = self.client.post(
            "/auth/login",
            json={
                "name": "Student One",
                "email": "student.one@mergington.edu",
                "password": "password123",
                "role": "Student",
            },
        )

        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["email"], "student.one@mergington.edu")
        self.assertEqual(payload["role"], "Student")

    def test_club_admin_can_register_and_login(self):
        response = self.client.post(
            "/auth/login",
            json={
                "name": "Admin One",
                "email": "admin.one@mergington.edu",
                "password": "password123",
                "role": "Club Admin",
            },
        )

        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["email"], "admin.one@mergington.edu")
        self.assertEqual(payload["role"], "Club Admin")

    def test_super_admin_can_register_and_login(self):
        response = self.client.post(
            "/auth/login",
            json={
                "name": "Super Admin",
                "email": "super.admin@mergington.edu",
                "password": "password123",
                "role": "Super Admin",
            },
        )

        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["email"], "super.admin@mergington.edu")
        self.assertEqual(payload["role"], "Super Admin")

    def test_invalid_role_is_rejected(self):
        response = self.client.post(
            "/auth/login",
            json={
                "name": "Invalid User",
                "email": "invalid@mergington.edu",
                "password": "password123",
                "role": "Guest",
            },
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("Invalid role", response.json()["detail"])


if __name__ == "__main__":
    unittest.main()
