# B9: Trello

## Auth Method
OAuth key+token

## Rate Limit
Provider-specific fair use; cache-first dashboard access | Free tier constraint: respected through TTL and retry/backoff policy

## Retry Policy
TTL: 900 | Backoff: exponential | Max retries: 3

## Response Schema
Key fields extracted:
- endpoint_id: string - endpoint identifier
- provider: string - source provider name
- metric.key: string - SOP trigger metric
- metric.value: number - current computed value
- series: array - chart-ready time series
- rows: array - table-ready records

## SOP This Powers
SOP ID: ESCALATION-016
SOP Name: Blocked Card Escalation SOP
Trigger Condition: trello_cards_blocked_days > 3
Assignee: Charan
SLA: 8 hours

## Fallback Provider
Sample-safe cached response when key/quota/network is unavailable

## Notes
Secrets are loaded from environment variables only. The widget shows last-updated and stale-cache state. Scraping endpoints include ToS and robots.txt notes in YAML configs.
