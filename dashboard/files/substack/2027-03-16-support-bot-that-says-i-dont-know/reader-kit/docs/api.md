# API

## Access
The API is available on Pro and Business plans. Create a key in Settings > Developers > API keys.

## Rate limits
Each API key can make 600 requests per minute. Requests above the limit receive HTTP 429 with a Retry-After header.

## Webhooks
Webhooks are sent for invoice.created, invoice.paid and invoice.overdue events. Failed webhook deliveries are retried 5 times over 24 hours.
