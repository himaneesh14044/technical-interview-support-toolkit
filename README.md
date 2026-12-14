# Technical Interview Support Toolkit

A practical, reusable toolkit for supporting technical interview preparation and candidate coordination. It demonstrates a structured workflow for translating a job description into a skills matrix, preparing role-specific interview material, tracking interview logistics, and communicating clearly with recruiters and candidates.

> **Portfolio/demo project:** All sample roles and candidate records are fictional. This repository demonstrates process design and lightweight tooling; it does not represent confidential client work or claim prior employment in recruiting.

## What is included

- **JD analysis:** A dependency-free Python utility that extracts likely technical skills from a job description and produces a CSV skills matrix.
- **Interview preparation:** Structured question packs for Python automation/SDET and backend engineering roles.
- **Scheduling:** A reusable interview schedule CSV with time-zone and confirmation fields.
- **Candidate tracking:** A minimal pipeline tracker using fictional sample records only.
- **Communication:** Recruiter coordination, confirmation, rescheduling, and follow-up templates.
- **Company research:** A repeatable company and interview-process research template.
- **Quality checks:** Unit tests and GitHub Actions CI.

## Quick start

Requires Python 3.10+; no third-party packages are required.

```bash
python jd_analysis/analyze_jd.py jd_analysis/sample_jd.md --output jd_analysis/generated_skill_matrix.csv
python -m unittest discover -s tests -v
```

The analyzer uses a transparent keyword catalogue. It is a first-pass assistant, not an ATS, an LLM, or a substitute for human review. Review synonyms, seniority, context, and must-have/nice-to-have distinctions before sharing a matrix.

## Suggested workflow

1. Read the JD and identify responsibilities, required skills, preferred skills, seniority, and domain context.
2. Run the analyzer to create a draft skills matrix.
3. Have a technical reviewer validate the matrix and add interview focus areas.
4. Prepare role-specific questions and evaluation signals.
5. Coordinate availability, time zones, interview links, and confirmations.
6. Track status and follow-ups using the templates.
7. Record only information needed for coordination; restrict access to candidate data and follow the applicable retention/privacy policy.

## Repository map

- `jd_analysis/` — analyzer, sample JD, and sample output.
- `interview_prep/` — role-specific interview packs.
- `scheduling/` — interview scheduling template.
- `candidate_tracking/` — candidate pipeline template.
- `communication/` — message templates.
- `company_research/` — research template.
- `tests/` — automated tests.

## Example output

The sample JD covers Python, REST APIs, SQL, Selenium, Playwright, CI/CD, Docker, and cloud fundamentals. The generated CSV records each detected skill, its category, and a prompt for human validation.

## Responsible use

- Use fictional or anonymized data in demos.
- Do not commit resumes, phone numbers, personal email addresses, interview links, access tokens, or confidential hiring notes.
- Treat automated extraction as a draft; validate against the complete JD.
- Keep candidate records in approved systems, not a public repository.

## About

Created as a practical work sample for a technical interview support role, drawing on software engineering and QA automation experience: understanding technical requirements, preparing technical material, maintaining clear documentation, and communicating with distributed stakeholders.
