
import unittest
from unittest.mock import Mock, patch

import student_scores


class TestStudentScores(unittest.TestCase):

    def test_average(self):
        students = [
            {"name": "A", "score": 80.0},
            {"name": "B", "score": 90.0}
        ]

        result = student_scores.get_average(students)

        self.assertEqual(result, 85.0)

    def test_average_with_no_students(self):
        with self.assertRaises(ValueError):
            student_scores.get_average([])

    @patch("student_scores.requests.get")
    def test_get_students(self, mock_get):
        response = Mock()

        response.json.return_value = [
            {
                "student_id": 7,
                "student": {"full_name": "A. Student"},
                "score": 91
            }
        ]

        mock_get.return_value = response

        students = student_scores.get_students()

        expected = [
            {"name": "A. Student", "score": 91.0}
        ]

        self.assertEqual(students, expected)
        response.raise_for_status.assert_called_once()

    @patch("student_scores.requests.get")
    def test_invalid_student_data(self, mock_get):
        response = Mock()
        response.json.return_value = ["not a record"]

        mock_get.return_value = response

        with self.assertRaises(ValueError):
            student_scores.get_students()


if __name__ == "__main__":
    unittest.main()
