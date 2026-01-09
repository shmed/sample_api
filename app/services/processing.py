import time
import random
from typing import List

class AIProcessor:
    """
    Simulates a heavy/expensive external AI service.
    In a real app, this would be an API client to OpenAI/Azure.
    """
    
    def generate_embedding(self, text: str) -> List[float]:
        # Simulate network/processing latency
        # High variance to simulate real world conditions
        time.sleep(random.uniform(0.1, 0.3))
        
        # Return fake 1536-dim embedding (shortened for readability)
        return [random.random() for _ in range(5)]

    def extract_metadata(self, text: str) -> dict:
        # Simulate another slow call
        time.sleep(0.05)
        return {"length": len(text), "detected_language": "en"}
