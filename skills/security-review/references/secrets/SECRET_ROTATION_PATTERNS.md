<!-- FRESHNESS: Always verify against official docs. Links may change. Last structured: 2026-03 -->

# Secret Rotation Patterns

## Authoritative sources

- GCP Secret Manager rotation: https://cloud.google.com/secret-manager/docs/rotation-recommendations
- AWS Secrets Manager rotation: https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html
- HashiCorp Vault dynamic secrets: https://developer.hashicorp.com/vault/docs/secrets
- Azure Key Vault rotation: https://learn.microsoft.com/en-us/azure/key-vault/secrets/tutorial-rotation

## The dual-key (overlap) rotation pattern

The safest rotation strategy ensures zero downtime by maintaining two valid credentials simultaneously during transition.

### Steps

1. **Create new credential**: generate a new key/password/certificate alongside the existing one. Both are valid.
2. **Distribute new credential**: update the secret manager version; trigger consumer redeployment or config reload.
3. **Verify new credential**: confirm all consumers successfully authenticate with the new credential (health checks, test queries).
4. **Revoke old credential**: only after all consumers are verified on the new credential, disable/delete the old one.
5. **Audit**: log the rotation event with timestamp, initiator, affected services, and verification result.

### Key requirements

- The external system (database, API provider) must support multiple valid credentials simultaneously.
- Consumers must reload secrets without full restart (signal-based reload, sidecar watcher, or periodic refresh).
- A rollback plan exists: if the new credential fails, consumers can revert to the old one before it is revoked.

## Cloud-native rotation

### GCP Secret Manager

- Use Cloud Scheduler + Cloud Function triggered by the `SECRET_ROTATE` Pub/Sub topic.
- Secret Manager sends rotation notifications via Pub/Sub when a secret's rotation period expires.
- The Cloud Function creates the new credential, updates the external system, and adds a new secret version.

### AWS Secrets Manager

- Built-in rotation with Lambda functions. AWS provides templates for RDS, Redshift, DocumentDB.
- Four-step Lambda: createSecret, setSecret, testSecret, finishSecret.
- Configure rotation schedule (days) and enable automatic rotation.

### HashiCorp Vault dynamic secrets

- Vault generates short-lived credentials on demand (no rotation needed -- credentials expire naturally).
- Supported backends: databases (PostgreSQL, MySQL, MongoDB), cloud IAM (AWS, GCP, Azure), PKI certificates.
- Lease duration controls credential lifetime; Vault automatically revokes expired leases.
- Best pattern for high-security environments: no long-lived credentials exist.

## Rotation frequency guidelines

| Secret type              | Recommended cadence | Notes                               |
|--------------------------|-------------------|---------------------------------------|
| Database passwords       | 30-90 days        | Automate; use dynamic secrets if possible |
| API keys (third-party)   | 90-365 days       | Depends on provider support           |
| TLS certificates         | 90 days or less   | Use ACME/Let's Encrypt auto-renewal   |
| Signing keys (JWT, HMAC) | 90-180 days       | Support key ID (kid) for overlap      |
| Encryption keys (KEK)    | Annually          | Re-wrap DEKs; do not re-encrypt all data |
| Service account keys     | Never create them | Use workload identity federation instead |

## Handling JWT/HMAC signing key rotation

1. Publish signing keys via JWKS endpoint with unique `kid` (key ID) per key.
2. New tokens are signed with the new key; old tokens remain valid until expiry.
3. Verifiers fetch JWKS and select the key matching the token's `kid` claim.
4. Remove the old key from JWKS after the longest possible token lifetime has elapsed.

## Incident response for leaked credentials

1. **Immediately revoke** the compromised credential (do not wait for rotation).
2. **Rotate** to a fresh credential using the dual-key pattern.
3. **Audit access logs** for the compromised credential to identify unauthorized use.
4. **Notify** affected parties and stakeholders per incident response policy.
5. **Post-mortem**: identify how the leak occurred and implement preventive controls.
