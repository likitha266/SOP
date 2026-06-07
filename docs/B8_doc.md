# B8: Airtable

## Auth Method
Bearer token

## Rate Limit
Provider-specific fair use; cache-first dashboard access | Free tier constraint: respected through TTL and retry/backoff policy

## Retry Policy
TTL: 1800 | Backoff: exponential | Max retries: 3

## Response Schema
Key fields extracted:
- endpoint_id: string - endpoint identifier
- provider: string - source provider name
- metric.key: string - SOP trigger metric
- metric.value: number - current computed value
- series: array - chart-ready time series
- rows: array - table-ready records

## SOP This Powers
SOP ID: ONBOARD-ESCALATE-015
SOP Name: Onboarding Escalation SOP
Trigger Condition: clients_past_onboarding_deadline > 0
Assignee: Charan
SLA: 4 hours

## Fallback Provider
Sample-safe cached response when key/quota/network is unavailable

## Notes
Secrets are loaded from environment variables only. The widget shows last-updated and stale-cache state. Scraping endpoints include ToS and robots.txt notes in YAML configs.
