import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from scripts.generate_data import generate_and_seed
import asyncio

if __name__ == "__main__":
    asyncio.run(generate_and_seed())
