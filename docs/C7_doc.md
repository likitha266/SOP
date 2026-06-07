# C7: India MCA CSV

## Auth Method
scrape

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
SOP ID: KYC-COMPLIANCE-022
SOP Name: KYC/Compliance Refresh SOP
Trigger Condition: mca_status_change_detected == 1
Assignee: Charan
SLA: 24 hours

## Fallback Provider
N/A

## Notes
Secrets are loaded from environment variables only. The widget shows last-updated and stale-cache state. Scraping endpoints include ToS and robots.txt notes in YAML configs.
