# Backend Engineer — Interview Pack

## Core areas and prompts

| Area | Sample question | What to listen for |
|---|---|---|
| API design | Design an endpoint for creating an order. | Validation, resource semantics, status codes, idempotency |
| Architecture | When would you split a service? | Domain boundaries, operational cost, deployment and data trade-offs |
| Databases | How would you diagnose a slow query? | Query plan, indexes, cardinality, lock contention |
| Reliability | How do you make a background job safe to retry? | Idempotency keys, bounded retries, dead-letter handling |
| Concurrency | How would you prevent overselling inventory? | Transactions, locking/optimistic concurrency, consistency model |
| Security | How should an API handle authorization? | Server-side checks, least privilege, object-level authorization |
| Observability | What would you monitor in production? | Structured logs, metrics, traces, SLOs, actionable alerts |
| Delivery | How do you deploy a risky change? | Small batches, feature flags, rollback, compatibility |

## System-design exercise

Design a service that accepts a customer request, validates it, persists it, and asynchronously notifies another system.

Ask the candidate to cover:
- API contract and validation
- Data model and consistency
- Queueing, retries, and duplicate delivery
- Authentication and authorization
- Rate limiting and failure isolation
- Monitoring, alerting, and operational recovery

## Behavioral prompts

- Describe a production issue you owned through resolution.
- Explain a technical trade-off you made and what you would change now.
- How do you review code constructively?
- How do you communicate delivery risk?

## Evaluation rubric

Rate each area from 1–4 and record evidence, not impressions: problem decomposition, correctness, scalability reasoning, security, reliability, communication. Calibrate expectations to the role level.
