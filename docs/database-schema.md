# Database Schema

## Table: prompt_pairs
*   `id`: Primary integer key.
*   `prompt`: Text containing original task.
*   `response_a`: Text containing LLM output variant A.
*   `response_b`: Text containing LLM output variant B.
*   `category`: Indexed classification context.

## Table: annotations
*   `id`: Primary integer key.
*   `pair_id`: Foreign Key pointing to `prompt_pairs.id`.
*   `annotator_id`: Indexed annotator identifier string.
*   `chosen`: Label output ('A', 'B', 'tie', 'skip').
