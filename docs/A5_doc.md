# A5: WHO GHO

## Auth Method
none

## Rate Limit
Provider-specific fair use; cache-first dashboard access | Free tier constraint: respected through TTL and retry/backoff policy

## Retry Policy
TTL: 86400 | Backoff: exponential | Max retries: 3

## Response Schema
Key fields extracted:
- endpoint_id: string - endpoint identifier
- provider: string - source provider name
- metric.key: string - SOP trigger metric
- metric.value: number - current computed value
- series: array - chart-ready time series
- rows: array - table-ready records

## SOP This Powers
SOP ID: COMPLIANCE-AUDIT-005
SOP Name: Compliance Audit SOP
Trigger Condition: who_ncd_mortality_worsened == 1
Assignee: Charan
SLA: 48 hours

## Fallback Provider
N/A

## Notes
Secrets are loaded from environment variables only. The widget shows last-updated and stale-cache state. Scraping endpoints include ToS and robots.txt notes in YAML configs.
