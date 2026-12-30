import unittest

from lintrules.latexpaperlint.rules import check_unescaped_named_math_operators as check


class MathOperatorTests(unittest.TestCase):
    def test_algorithm_variables(self):
        self.assertEqual(check(r"r_{max} \leftarrow 0", "math"), [])
        self.assertEqual(check(r"P_{rep} \leftarrow \emptyset", "math"), [])

    def test_only_the_operator_is_flagged(self):
        for name in ("sin", "cos", "tan", "log", "max", "min"):
            with self.subTest(name=name):
                self.assertEqual(check(f"r_{{{name}}}={name}(a,b)", "math"), [(8, 11)])

    def test_operator_with_a_subscript_label(self):
        self.assertEqual(check("max_ { min }", "math"), [(0, 3)])

    def test_expression_in_a_subscript(self):
        self.assertEqual(check("r_{max(a,b)}", "math"), [(3, 6)])

    def test_escaped_underscore(self):
        self.assertEqual(check(r"r\_{max}", "math"), [(4, 7)])

    def test_commands_and_longer_words(self):
        self.assertEqual(check(r"\max(a,b) \setminus single", "math"), [])

    def test_outside_math(self):
        self.assertEqual(check("max(a,b)", "paragraph"), [])
