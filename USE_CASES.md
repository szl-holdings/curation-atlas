# Use Cases

1. A reviewer audits repository-file drift in the public-source curation audit for the `szl-holdings` GitHub organization. The React frontend presents that drift for the sampled public repositories.
2. A reviewer examines policy-history signals and consistency scores in the React frontend. The scores describe only the sampled public repositories and are not an organization-wide certification.
3. A researcher reviews the research comparison presented by the React frontend. The comparison is part of the public-source curation audit alongside repository-file drift, policy-history signals, and consistency scores.
4. An operator uses the optional Python FastAPI service to perform a bounded public GitHub scan with a sample size of 4, 6, or 8 public repositories. The service returns the AuditResult v1 contract for that scan.
5. A reviewer interprets MEASURED as a fresh source observation that completed the declared scan and BLOCKED as retained incomplete evidence. Successful observations are cached for ten minutes with their original observedAt timestamp.

## What this tool cannot do

- Neither the React frontend nor the optional Python FastAPI service edits repositories or enforces policy.
- The service does not accept an arbitrary organization; the audit is for the szl-holdings GitHub organization.
- The service does not accept a private-repository token from a browser.
- The service accepts no write action.
- The service accepts no model decode.
- The service accepts no policy change.
- Sample sizes are limited to 4, 6, or 8 public repositories.
- Consistency scores describe only the sampled public repositories and do not provide an organization-wide certification.
- BLOCKED retains incomplete evidence and does not represent a fresh source observation that completed the declared scan.
- Successful observations cached for ten minutes retain their original observedAt timestamp.
- HTTP 429 and 503 are recorded as failures, not audit results.
- A browser-exported digest is not a signed Khipu receipt.
- The repository is a source candidate, not a deployment receipt.
