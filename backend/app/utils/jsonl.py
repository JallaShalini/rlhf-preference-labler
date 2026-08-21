import json
from typing import Iterable, Any

def generate_jsonl(generator: Iterable[Any]):
    for item in generator:
        if hasattr(item, "model_dump"):
            yield json.dumps(item.model_dump()) + "\n"
        else:
            yield json.dumps(item) + "\n"
