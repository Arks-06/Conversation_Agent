# backend/seed_db.py
import time

def load_data():
    print("1. Waking up the embedding model...")
    # We import inside the function so we can track exactly when it loads
    from app.db.knowledge import knowledge_base 
    
    print("2. Model loaded! Connecting to PostgreSQL...")
    test_information = [
        "The system architecture uses FastAPI on port 8001.",
        "The user's secret codeword is 'Supernova'.",
        "The frontend is built using Reflex and Vanilla JavaScript."
    ]
    
    print("3. Starting the embedding process (CPU computation)...")
    start_time = time.time()
    
    # FIX: Loop through the strings and use the new unified insert() method
    for index, text in enumerate(test_information):
        knowledge_base.insert(
            name=f"core_system_fact_{index}", 
            text_content=text
        )
    
    end_time = time.time()
    print(f"4. SUCCESS! Embedded and seeded in {round(end_time - start_time, 2)} seconds!")

if __name__ == "__main__":
    load_data()