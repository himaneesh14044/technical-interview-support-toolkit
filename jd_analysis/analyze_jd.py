"""Extract likely technical skills from a job description into a reviewable CSV.

This is a transparent keyword-based first pass, not an AI model or ATS.
"""
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

SKILL_CATALOG = {
    "Programming": ["python", "java", "javascript", "typescript", "c#", ".net", "go", "ruby"],
    "Test Automation": ["selenium", "playwright", "cypress", "robot framework", "pytest", "junit"],
    "API & Integration": ["rest api", "restful", "graphql", "postman", "microservices"],
    "Data": ["sql", "postgresql", "mysql", "mongodb", "redis"],
    "Cloud & DevOps": ["aws", "azure", "gcp", "docker", "kubernetes", "ci/cd", "jenkins", "github actions"],
    "Performance": ["jmeter", "k6", "locust", "load testing", "performance testing"],
    "Ways of Working": ["agile", "scrum", "jira", "code review"],
}


def extract_skills(text: str) -> list[dict[str, str]]:
    """Return catalog matches in stable category/catalog order."""
    normalized = re.sub(r"\s+", " ", text.lower())
    matches = []
    for category, skills in SKILL_CATALOG.items():
        for skill in skills:
            pattern = rf"(?<![\w+#.]){re.escape(skill.lower())}(?![\w+#.])"
            if re.search(pattern, normalized):
                matches.append({
                    "skill": skill,
                    "category": category,
                    "evidence": "Keyword found in source JD",
                    "review_status": "Needs human review",
                    "interview_focus": "",
                })
    return matches


def write_matrix(rows: list[dict[str, str]], output_path: Path) -> None:
    fields = ["skill", "category", "evidence", "review_status", "interview_focus"]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Path to a JD text or Markdown file")
    parser.add_argument("--output", type=Path, default=Path("skill_matrix.csv"))
    args = parser.parse_args()

    if not args.input.is_file():
        parser.error(f"Input file not found: {args.input}")

    rows = extract_skills(args.input.read_text(encoding="utf-8"))
    write_matrix(rows, args.output)
    print(f"Found {len(rows)} catalogued skills. Draft matrix: {args.output}")
    print("Review matches manually; absence of a match does not mean a skill is absent.")


if __name__ == "__main__":
    main()
