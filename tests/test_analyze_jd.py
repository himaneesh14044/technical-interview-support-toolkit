import tempfile
import unittest
from pathlib import Path

from jd_analysis.analyze_jd import extract_skills, write_matrix


class AnalyzeJobDescriptionTests(unittest.TestCase):
    def test_extracts_known_skills_case_insensitively(self):
        rows = extract_skills("Build tests with PYTHON, Selenium and REST API; deploy with Docker.")
        found = {row["skill"] for row in rows}
        self.assertEqual(found, {"python", "selenium", "rest api", "docker"})

    def test_does_not_duplicate_repeated_mentions(self):
        rows = extract_skills("Python Python python")
        self.assertEqual([row["skill"] for row in rows], ["python"])

    def test_empty_text_returns_no_matches(self):
        self.assertEqual(extract_skills(""), [])

    def test_writes_csv_with_headers(self):
        rows = extract_skills("Use Playwright")
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "matrix.csv"
            write_matrix(rows, output)
            content = output.read_text(encoding="utf-8")
            self.assertIn("skill,category,evidence,review_status,interview_focus", content)
            self.assertIn("playwright", content)


if __name__ == "__main__":
    unittest.main()
