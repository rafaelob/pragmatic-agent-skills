<!-- FRESHNESS: Always verify against official docs. Links may change. Last structured: 2026-06-04. Action version pins re-verified 2026-07-28 (actions/checkout v7, google-github-actions/auth v3). -->

# CI/CD Workload Identity Federation

## Authoritative sources

- GitHub Actions OIDC security hardening: https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/about-security-hardening-with-openid-connect
- GCP Workload Identity Federation: https://cloud.google.com/iam/docs/workload-identity-federation
- AWS OIDC identity provider for GitHub Actions: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_oidc.html
- Azure Federated identity credentials: https://learn.microsoft.com/en-us/entra/workload-id/workload-identity-federation
- GitLab CI OIDC: https://docs.gitlab.com/ee/ci/cloud_services/

## Why workload identity over static keys

| Aspect             | Static service account key       | Workload identity federation     |
|--------------------|----------------------------------|-----------------------------------|
| Credential lifetime| Long-lived (until manually revoked)| Short-lived (minutes, auto-expiring)|
| Leak risk          | High (stored in CI secrets)      | Minimal (no persistent credential)|
| Rotation           | Manual                           | Automatic (every job gets a fresh token)|
| Scope              | Full SA permissions always        | Scoped per job via conditions     |
| Audit              | Hard to distinguish job invocations| Each token is traceable to a specific run|

## How it works

1. CI system (GitHub, GitLab, etc.) issues an OIDC JWT token for each job, signed by the CI provider.
2. Cloud provider's Workload Identity Pool validates the OIDC token against the CI provider's JWKS endpoint.
3. If the token's claims match the configured conditions (repo, branch, environment), a short-lived cloud access token is issued.
4. The CI job uses the short-lived token to authenticate to cloud APIs. Token expires after the job.

## GitHub Actions + GCP configuration

### GCP side (one-time setup)

```bash
# Create workload identity pool
gcloud iam workload-identity-pools create "github-pool" \
  --location="global" \
  --display-name="GitHub Actions Pool"

# Create OIDC provider
gcloud iam workload-identity-pools providers create-oidc "github-provider" \
  --location="global" \
  --workload-identity-pool="github-pool" \
  --issuer-uri="https://token.actions.githubusercontent.com" \
  --attribute-mapping="google.subject=assertion.sub,attribute.repository=assertion.repository,attribute.ref=assertion.ref"

# Grant SA impersonation scoped to specific repo
gcloud iam service-accounts add-iam-policy-binding "deploy-sa@PROJECT.iam.gserviceaccount.com" \
  --role="roles/iam.workloadIdentityUser" \
  --member="principalSet://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/github-pool/attribute.repository/ORG/REPO"
```

### GitHub Actions workflow

```yaml
permissions:
  id-token: write  # Required for OIDC token
  contents: read

steps:
  - uses: actions/checkout@<full-sha>  # current major v7 (verified 2026-07-28); pin to full SHA

  - id: auth
    uses: google-github-actions/auth@<full-sha>  # pin third-party actions to full SHA (current major v3, verified 2026-07-28; v3 bumped its runtime to Node 24 and dropped legacy parameters -- check migration notes before upgrading from v2)
    with:
      workload_identity_provider: "projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/github-pool/providers/github-provider"
      service_account: "deploy-sa@PROJECT.iam.gserviceaccount.com"

  - name: Deploy
    run: gcloud run deploy ...
```

## Scope restriction best practices

- **Repository**: restrict trust to specific `org/repo` (never trust all repos in an org).
- **Branch**: restrict production deploys to `refs/heads/main` only.
- **Environment**: use GitHub Environments with required reviewers; match environment name in the OIDC condition.
- **Subject claim**: customize the subject claim format for maximum specificity.
- **Principle**: grant the narrowest IAM role possible to the impersonated service account.

## Other CI systems

### GitLab CI + GCP/AWS

- GitLab generates OIDC tokens via the `id_tokens` keyword in `.gitlab-ci.yml`. The legacy `CI_JOB_JWT`/`CI_JOB_JWT_V2` variables were deprecated in GitLab 15.9 and removed in GitLab 17.0 -- do not use them. Configure the cloud provider to trust GitLab's OIDC issuer.

  ```yaml
  job_needing_oidc_auth:
    id_tokens:
      GITLAB_OIDC_TOKEN:
        aud: <bound-audience>   # must match the cloud provider's expected audience
    script:
      - echo "$GITLAB_OIDC_TOKEN"  # exchange for short-lived cloud credentials
  ```

- Scope trust using `project_path`, `ref`, and `environment` claims.

### Cloud Build (GCP-native)

- Cloud Build runs with a service account by default. Use a dedicated, least-privilege SA per trigger.
- For cross-project access, use Workload Identity Federation between projects.

## Common mistakes

- Trusting all repositories in an organization (any repo can assume the role).
- Not restricting to specific branches (feature branches can deploy to production).
- Using overly broad IAM roles on the impersonated service account.
- Forgetting to set `permissions.id-token: write` in GitHub Actions (OIDC token is not generated).
- Not testing the OIDC flow on a non-production environment first.
