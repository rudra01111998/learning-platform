"""Runner engine tests: syntax, logic, runtime, timeout and passing code.

Run from the code-runner folder:  python -m unittest discover -s tests -v
"""

import unittest

from runner.engine import run_python

SUM_TESTS = [
    {"input_data": "[1, 2, 3]", "expected_output": "6", "is_hidden": False, "explanation": "1+2+3"},
    {"input_data": "[]", "expected_output": "0", "is_hidden": False, "explanation": "empty"},
    {"input_data": "[-2, 5, 10]", "expected_output": "13", "is_hidden": True, "explanation": "hidden"},
]


class RunPythonTests(unittest.TestCase):
    def test_passing_code(self):
        result = run_python(
            "def sum_numbers(numbers):\n    total = 0\n    for n in numbers:\n        total += n\n    return total\n",
            SUM_TESTS,
            function_name="sum_numbers",
        )
        self.assertEqual(result["feedback_kind"], "passed")
        self.assertEqual(result["passed_tests"], 3)
        self.assertEqual(result["score"], 100.0)
        # Hidden test details must not leak back to the learner.
        hidden = result["test_results"][2]
        self.assertNotIn("input_data", hidden)
        self.assertNotIn("actual_output", hidden)

    def test_syntax_error_reports_line(self):
        result = run_python("def sum_numbers(numbers)\n    return 0\n", SUM_TESTS)
        self.assertEqual(result["feedback_kind"], "syntax")
        self.assertEqual(result["line_number"], 1)

    def test_logic_failure_shows_expected_vs_actual(self):
        result = run_python(
            "def sum_numbers(numbers):\n    return 0\n", SUM_TESTS, function_name="sum_numbers"
        )
        self.assertEqual(result["feedback_kind"], "logic")
        self.assertEqual(result["passed_tests"], 1)  # Only the empty-list case.
        first = result["test_results"][0]
        self.assertEqual(first["status"], "failed")
        self.assertEqual(first["actual_output"], "0")
        self.assertEqual(first["expected_output"], "6")

    def test_runtime_error(self):
        result = run_python(
            "def sum_numbers(numbers):\n    return numbers[100]\n",
            SUM_TESTS,
            function_name="sum_numbers",
        )
        self.assertEqual(result["feedback_kind"], "runtime")
        self.assertIn("IndexError", result["test_results"][0]["error"])

    def test_timeout_kills_infinite_loop(self):
        result = run_python(
            "def sum_numbers(numbers):\n    while True:\n        pass\n",
            SUM_TESTS,
            function_name="sum_numbers",
            timeout_seconds=0.5,
        )
        self.assertEqual(result["feedback_kind"], "timeout")

    def test_string_expected_output_and_dict_result(self):
        result = run_python(
            "def get_name(data):\n    return data.get('user', {}).get('name', 'Unknown')\n",
            [
                {"input_data": "{'user': {'name': 'Dushyant'}}", "expected_output": "Dushyant", "is_hidden": False},
                {"input_data": "{}", "expected_output": "Unknown", "is_hidden": False},
            ],
            function_name="get_name",
        )
        self.assertEqual(result["feedback_kind"], "passed")

    def test_network_is_blocked(self):
        result = run_python(
            "import socket\n\ndef probe(x):\n    socket.create_connection(('example.com', 80), timeout=1)\n    return x\n",
            [{"input_data": "1", "expected_output": "1", "is_hidden": False}],
            function_name="probe",
            timeout_seconds=2,
        )
        self.assertEqual(result["feedback_kind"], "runtime")

    def test_output_is_truncated(self):
        result = run_python(
            "def noisy(x):\n    print('x' * 100000)\n    return x\n",
            [{"input_data": "1", "expected_output": "1", "is_hidden": False}],
            function_name="noisy",
        )
        self.assertLessEqual(len(result["stdout"]), 4100)


if __name__ == "__main__":
    unittest.main()
