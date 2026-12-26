import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "api"))
import logic

class ApiLogicTests(unittest.TestCase):
    def test_index(self):
        self.assertEqual(logic.index()["message"], "Hello from the API container!")

    def test_updated_route(self):
        self.assertEqual(logic.hello()["message"], "Hello from updated API!")

    def test_database_query_mock(self):
        # Vérifie le contrat SQL sans prétendre contacter PostgreSQL.
        connect = MagicMock()
        conn = connect.return_value
        cursor = conn.cursor.return_value.__enter__.return_value
        cursor.fetchone.return_value = ("TEST VERSION (mock)",)
        self.assertEqual(logic.database_version(connect), {"postgres_version": "TEST VERSION (mock)"})
        cursor.execute.assert_called_once_with("SELECT version();")
        conn.close.assert_called_once()

if __name__ == "__main__":
    unittest.main()
