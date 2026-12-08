import unittest
from datetime import date
from unittest.mock import patch

from main import _solicitar_data_inicio


class StartDatePromptTests(unittest.TestCase):
    def test_reprompts_until_a_valid_date_is_entered(self):
        with patch(
            "builtins.input",
            side_effect=["", "31/02/2026", "08/12/2026"],
        ) as input_mock:
            with patch("builtins.print"):
                result = _solicitar_data_inicio()

        self.assertEqual(result, date(2026, 12, 8))
        self.assertEqual(input_mock.call_count, 3)


if __name__ == "__main__":
    unittest.main()
