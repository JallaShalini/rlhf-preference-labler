import asyncio
import sys
import os
import json

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.services.llm_service import llm_service
from app.core.database import SessionLocal, engine
from app.models.prompt_pair import PromptPair
from app.models.base import Base

async def generate_and_seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    # Check if we already have data
    if db.query(PromptPair).count() > 0:
        print("Data already exists. Skipping generation.")
        db.close()
        return

    json_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'data', 'seed_prompts.json')
    if not os.path.exists(json_path):
        print(f"Seed file not found at {json_path}")
        db.close()
        return

    with open(json_path, 'r') as f:
        prompts = json.load(f)

    for item in prompts:
        prompt_text = item['prompt']
        category = item['category']
        
        # Generate two somewhat different responses
        resp_a = await llm_service.generate_response(prompt_text, temperature=0.7)
        resp_b = await llm_service.generate_response(prompt_text, temperature=0.9)
        
        # fallback if somehow they are exactly the same
        if resp_a == resp_b:
            resp_b += " (Variant)"

        pair = PromptPair(
            prompt=prompt_text,
            response_a=resp_a,
            response_b=resp_b,
            category=category
        )
        db.add(pair)
        db.flush() # to get pair.id
        
        # Insert a default, empty annotation so the 'labels' view sees it
        from app.models.annotation import Annotation
        ann = Annotation(
            pair_id=pair.id,
            annotator_id="system_unlabeled",
            chosen=None
        )
        db.add(ann)
    
    db.commit()
    db.close()
    print("Database seeded with generated responses.")

if __name__ == "__main__":
    asyncio.run(generate_and_seed())
