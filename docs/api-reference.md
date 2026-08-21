# API Reference

*   `GET /api/health`
    *   **Description**: Confirms the backend API and database connection are responsive.
*   `GET /api/pairs/next?annotator_id={annotator_id}`
    *   **Description**: Fetches an active `prompt_pair` not yet evaluated by the submitting annotator.
*   `POST /api/labels`
    *   **Description**: Post new pairwise evaluation payload tracking `{pair_id, annotator_id, chosen}`.
*   `GET /api/analytics`
    *   **Description**: Synthesizes and returns distribution statistics and Cohen's aggregate inter-rater agreement dynamically based on all logged labels.
*   `GET /api/export`
    *   **Description**: Parses relational databases mapping, discarding skips/ties, computing dual chosen/rejected structures, and serving a `JSONL` MIME type file automatically download prompt strings.
