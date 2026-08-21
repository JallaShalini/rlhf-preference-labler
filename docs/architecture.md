# Architecture Overview

This project implements a full-stack data labeling platform designed for Reinforcement Learning from Human Feedback (RLHF). 

## High Level Components

1. **Frontend (React + Vite)**: A keyboard-optimized interactive labeling interface. Allows annotators to evaluate AI model outputs rapidly at scale.
2. **Backend (FastAPI)**: REST API utilizing Pydantic for validation and SQLAlchemy as the ORM. Handles querying for active prompt-pairs, logging preferences, and generating analytic metadata.
3. **Database (PostgreSQL)**: Highly relational data layer utilizing Alembic migrations. Normalizes logic between standard prompt-responses (`prompt_pairs` table) and human evaluations (`annotations` table).
4. **LLM Engine (Ollama / Local-mocked Generation)**: Bootstraps the database initially via synthetic completion generations to pair a dual-response struct to arbitrary seeded prompts.
5. **Downstream API & Validator**: Generates industry-standard `JSONL` outputs bridging the annotated data straight to standard LLM optimization pipelines.
