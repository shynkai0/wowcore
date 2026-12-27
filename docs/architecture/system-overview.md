# System overview

## Design goals

1. Reproducibility: every scientific output can be regenerated from versioned code, input identifiers, and explicit parameters.
2. Evidence separation: observed records, derived quantities, simulations, and unknowns remain visibly distinct.
3. Auditability: preserve source URLs, retrieval metadata, checksums, code revision, and parameter manifests.
4. Replaceability: scientific calculations do not depend on the web UI, API framework, cloud provider, or LLM.
5. Safe operation: private infrastructure, credentials, and original source artifacts are not exposed through public endpoints.

## Logical components

- **Web client** — React + TypeScript; visualizes datasets, instrument models, uncertainty, and provenance.
- **Scientific core** — Python package containing domain types, transformations, instrument response models, and statistical methods.
- **API** — FastAPI adapter for validated requests and result retrieval.
- **Worker** — executes long-running simulations and batch analyses asynchronously.
- **Metadata store** — PostgreSQL for sources, datasets, runs, parameters, and artifact relationships.
- **Object storage** — immutable source scans and generated artifacts, addressed by content hash.
- **Git** — source code, tests, schemas, small manifests, and review history.

## Data flow

1. Register a source and its provenance.
2. Ingest or transcribe a source into a dataset with an evidence classification.
3. Validate schema, units, sampling conventions, and integrity constraints.
4. Execute a versioned analysis with explicit parameters.
5. Store outputs with input hashes, code revision, environment, and run metadata.
6. Present results with classification and limitations.

## Deployment boundaries

Cloud environments are separated into development, staging, and production. Public browser access must go through an authenticated HTTPS application boundary. Databases, workers, object storage, and internal APIs must not be exposed directly. Secrets belong in a managed secret store, never in Git.

## LLM boundary

An LLM may assist with literature discovery, source extraction, code review, and explanation. It is not an authority for classifying evidence, modifying source observations, validating scientific conclusions, or promoting a hypothesis to a finding. Such transitions require deterministic checks and human review.

## Deferred decisions

Cloud vendor, identity provider, queue technology, object-storage implementation, and production observability stack remain undecided until requirements and cost constraints are evaluated.
