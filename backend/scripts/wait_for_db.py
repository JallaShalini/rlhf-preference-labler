import time
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from sqlalchemy.exc import OperationalError
from app.core.database import engine

def wait_for_db(max_retries=30, delay=2):
    retries = 0
    while retries < max_retries:
        try:
            with engine.connect() as connection:
                print("Successfully connected to the database.")
                return
        except OperationalError:
            retries += 1
            print(f"Database unavailable, waiting {delay} seconds... ({retries}/{max_retries})")
            time.sleep(delay)
    
    print("Could not connect to database after maximum retries.")
    sys.exit(1)

if __name__ == "__main__":
    wait_for_db()
