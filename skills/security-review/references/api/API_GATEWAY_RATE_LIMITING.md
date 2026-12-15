<!-- FRESHNESS: Always verify against official docs. Links may change. Last structured: 2026-03 -->
# API Gateway & Rate Limiting Patterns

Official references:
- https://cloud.google.com/api-gateway/docs
- https://docs.aws.amazon.com/apigateway/
- https://learn.microsoft.com/en-us/azure/api-management/
- https://cheatsheetseries.owasp.org/cheatsheets/Denial_of_Service_Cheat_Sheet.html

## Rate Limiting Algorithms

### Token bucket
- Tokens are added at a fixed rate; each request consumes a token.
- Allows short bursts up to bucket capacity while enforcing sustained rate.
- Best for: APIs that tolerate brief traffic spikes but need long-term limits.

### Sliding window log
- Records timestamps of each request; counts requests within the window.
- Exact count but higher memory usage (stores each request timestamp).
- Best for: strict rate enforcement with no burst tolerance.

### Sliding window counter
- Combines fixed window counters with weighted overlap calculation.
- Approximates sliding window with lower memory (two counters per key).
- Best for: balance of accuracy and efficiency at scale.

### Fixed window counter
- Counts requests in fixed time windows (e.g., per minute).
- Simple but allows burst at window boundaries (2x rate possible).
- Best for: simple use cases where boundary bursts are acceptable.

## Rate Limiting Dimensions
- **Per client/API key**: prevent any single consumer from monopolizing resources.
- **Per user/account**: prevent abuse across multiple API keys for the same account.
- **Per endpoint**: apply stricter limits on expensive or sensitive operations.
- **Per IP**: catch unauthenticated abuse; combine with client-based limits.
- **Global**: protect overall service capacity regardless of individual limits.

## Gateway-Level Security Controls

### Request validation
- Validate request schemas against OpenAPI/Protobuf definitions at the gateway.
- Reject malformed requests before they reach backend services.
- Enforce content-type headers and reject unexpected types.

### Payload size limits
- Set maximum request body size (e.g., 1MB for APIs, larger for file uploads).
- Set maximum header size to prevent header-based DoS.
- For pagination: enforce maximum page size at the gateway.

### Throttling and backpressure
- Return `429 Too Many Requests` with `Retry-After` header.
- Implement graduated response: warn -> throttle -> block -> ban.
- Use circuit breakers to protect backend services from cascading failures.

### CORS configuration
```
Access-Control-Allow-Origin: https://app.example.com
Access-Control-Allow-Methods: GET, POST, PUT, DELETE
Access-Control-Allow-Headers: Authorization, Content-Type
Access-Control-Max-Age: 3600
Access-Control-Allow-Credentials: true
```
- Never use `*` with `Allow-Credentials: true`.
- Allowlist specific origins; validate dynamically if multiple origins are needed.

## Bot and Abuse Detection

### Signal-based detection
- Analyze request patterns: frequency, timing regularity, header anomalies.
- Check for missing or anomalous headers (Accept, Accept-Language, User-Agent).
- Monitor for sequential resource enumeration (ID scanning).

### Progressive challenges
1. **Passive signals**: fingerprinting, behavioral analysis (no user impact).
2. **Transparent challenges**: JavaScript challenges, proof-of-work (minimal UX impact).
3. **Interactive challenges**: CAPTCHA (last resort; impacts legitimate users).

### API key best practices
- Hash keys at rest; never store plaintext.
- Scope keys: per-service, per-environment, per-permission set.
- Set expiration and enforce rotation (30-90 day cadence for sensitive keys).
- Implement immediate revocation capability.
- Log all key usage for audit and anomaly detection.
- Never embed keys in client-side code; use backend-for-frontend or proxy patterns.

## Response Headers for Rate Limiting
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 42
X-RateLimit-Reset: 1678901234
Retry-After: 30
```
- Communicate limits to well-behaved clients.
- Use `Retry-After` with 429 responses to guide retry behavior.
