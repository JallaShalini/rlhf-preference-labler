import json

categories = ['factual_qa', 'creative_writing', 'code_generation', 'summarization', 'reasoning']
prompts_data = []

# Generate 50 prompts (10 per category)
for i in range(1, 11):
    prompts_data.append({"id": len(prompts_data)+1, "category": "factual_qa", "prompt": f"What is the population of country {i} in the world?"})
    prompts_data.append({"id": len(prompts_data)+1, "category": "creative_writing", "prompt": f"Write a short story about a magical object {i}."})
    prompts_data.append({"id": len(prompts_data)+1, "category": "code_generation", "prompt": f"Write a Python script to sort an array using algorithm {i}."})
    prompts_data.append({"id": len(prompts_data)+1, "category": "summarization", "prompt": f"Summarize the plot of the famous novel number {i}."})
    prompts_data.append({"id": len(prompts_data)+1, "category": "reasoning", "prompt": f"If an object travels at {i}00 mph for {i} hours, how far does it go?"})

import csv

with open('data/seed_prompts.json', 'w') as f:
    json.dump(prompts_data, f, indent=2)

with open('data/seed_prompts.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['id', 'category', 'prompt'])
    writer.writeheader()
    writer.writerows(prompts_data)
