# RLHF Preference Labeler

A full-stack, production-ready web application for labeling Large Language Model (LLM) responses to support Reinforcement Learning from Human Feedback (RLHF). This platform mirrors internal alignment tools used at top AI research labs.

## Features
- **Rapid Annotation Workflow**: A highly optimized UI using React with keyboard shortcuts (`A`, `B`, `T`, `S`) for instant labeling.
- **Robust Database Schema**: Fully normalized PostgreSQL design (`prompt_pairs` and `annotations` tables) supporting multi-annotator inter-rater analytics without overwriting data.
- **Downstream Generation**: Exports fully structured `labels.jsonl` files natively formatted for generic LLM reward-model algorithms.
- **Containerized Orchestration**: Automated deployments using `docker-compose.yml`, deploying FastAPI, Postgres, and the React client synchronously with robust database entrypoint polling.

## Prerequisites
- Docker & Docker Compose
- (Optional) Python 3.10+ / Node.js 18+ for local uncontainerized development

## Getting Started

1. Clone the repository natively.
2. Initialize environment parameters by duplicating `.env.example` over to `.env`:
   ```bash
   cp .env.example .env
   ```
3. Boot the complete cluster via Docker:
   ```bash
   docker-compose up --build
   ```

Wait approximately 30-45 seconds for `backend` dependency resolution, Alembic database migrations, and auto-seeding. Once the network declares functionality, access the UI natively via `http://localhost:5173`. 

Direct API access allows backend monitoring via `http://localhost:8000/api/health`.

## Advanced Validation

To simulate a downstream reward-model algorithm parsing the annotations out of this application's API, execute native schema validation by invoking Python:

```bash
curl -o export.jsonl http://localhost:8000/api/export
python downstream/validate_data.py export.jsonl
```
