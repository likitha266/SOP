# C5: Yahoo Finance

## Auth Method
scrape disabled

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
SOP ID: PROVIDER-SWAP-024
SOP Name: Provider Swap Audit SOP
Trigger Condition: yahoo_finance_disabled == 1
Assignee: Charan
SLA: 168 hours

## Fallback Provider
Alpha Vantage B1 proxy

## Notes
Secrets are loaded from environment variables only. The widget shows last-updated and stale-cache state. Scraping endpoints include ToS and robots.txt notes in YAML configs.
