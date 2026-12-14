# Python Automation Engineer / SDET — Interview Pack

Use this as a preparation outline, not a script to memorize. Tailor examples to the actual JD and the candidate's genuine experience.

## Technical areas

| Area | Sample question | Strong answer signals |
|---|---|---|
| Python | How do you structure a maintainable automation framework? | Clear layers, fixtures, configuration, reusable clients, logging, deterministic tests |
| Selenium | How do you handle flaky UI tests? | Root-cause analysis, explicit waits, stable locators, isolation; avoids blind sleeps |
| Playwright | How would you use fixtures and parallel execution? | Browser/context/page lifecycle, test isolation, worker-safe data |
| API testing | How do you validate a REST endpoint? | Status, schema, headers, business rules, negative cases, auth, idempotency |
| SQL | How do you verify data created by an API? | Transaction awareness, joins, unique identifiers, cleanup |
| CI/CD | What should a test pipeline publish? | Results, logs, screenshots/traces, clear failure gates |
| Performance | How do you design a load test? | Workload model, arrival rate/VUs, baseline, thresholds, monitoring |

## Scenario prompts

1. A UI test fails only in CI. Describe your investigation sequence.
2. An endpoint returns HTTP 200 but creates duplicate records. What tests would you add?
3. A suite takes 90 minutes. How would you reduce feedback time without reducing meaningful coverage?
4. A load test shows rising latency while throughput stays flat. What would you inspect?
5. A test depends on shared mutable data. How would you make it parallel-safe?

## Behavioral prompts

- Describe a defect you found through exploratory testing.
- Explain how you communicated a release risk to a non-technical stakeholder.
- Give an example of improving a test process.
- Describe a time requirements were ambiguous and how you clarified them.

## Evaluation notes

Assess correctness, clarity, trade-off awareness, debugging approach, test design, and ability to explain real examples. Do not score candidates on familiarity with this document.
