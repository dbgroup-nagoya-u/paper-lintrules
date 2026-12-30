import unittest

from lintrules.latexpaperlint.rules import check_numeric_range_dash as check
from lintrules.latexpaperlint.rules import get_code


class NumericRangeDashTests(unittest.TestCase):
    def test_issue_183_subfloat(self):
        text = (
            r"\subfloat[SIFT1M\protect\\距離計算の回数(100, 400)]"
            r"{\includegraphics[width=1.6in]{./figures/sift1-4.pdf}}%"
        )
        self.assertEqual(check(text, "paragraph"), [])

    def test_graphics_path_forms(self):
        for text in (
            r"\includegraphics{figures/1-4/plot2-5.pdf}",
            r'\includegraphics* [width=1.6in] {"plot 1-4.pdf"}',
            r"\includegraphics[0,0][100,100]{plot1-4.pdf}",
            r"\includegraphics[alt={Results [draft]}]{{plot1-4}.pdf}",
            r"\includegraphics{plot\}1-4.pdf}",
        ):
            with self.subTest(text=text):
                self.assertEqual(check(text, "paragraph"), [])

    def test_body_and_caption_on_the_same_line(self):
        for text in (
            r"Read pages 17-20. \includegraphics{plot1-4.pdf}",
            r"\includegraphics{plot1-4.pdf} Read pages 17 - 20.",
            r"\subfloat[Pages 17-20]{\includegraphics{plot1-4.pdf}}",
            r"\includegraphics[alt={Pages 17-20}]{plot1-4.pdf}",
            r"\includegraphics{plot1-4.pdf} Read pages 17-20. \includegraphics{plot2-5.pdf}",
            r"\includegraphics{midrule1-4.pdf} Read pages 17-20.",
        ):
            with self.subTest(text=text):
                self.assertEqual(check(text, "paragraph"), [(0, len(text))])

    def test_multiple_graphics_with_correct_body_range(self):
        text = r"\includegraphics{plot1-4.pdf} Pages 17--20. \includegraphics{plot2-5.pdf}"
        self.assertEqual(check(text, "paragraph"), [])

    def test_similar_or_incomplete_command_does_not_mask_text(self):
        for text in (
            r"\includegraphicsnote{Pages 17-20}",
            r"\\includegraphics{Pages 17-20}",
            r"\includegraphics{plot1-4.pdf",
        ):
            with self.subTest(text=text):
                self.assertEqual(check(text, "paragraph"), [(0, len(text))])

    def test_existing_rule_behavior(self):
        text = "Read pages 17-20."
        self.assertEqual(get_code(check), "DC013")
        self.assertEqual(check(text, "paragraph"), [(0, len(text))])
        self.assertEqual(check("Read pages 17--20.", "paragraph"), [])
        self.assertEqual(check(r"\midrule 17-20", "paragraph"), [])
        self.assertEqual(check(text, "math"), [])
