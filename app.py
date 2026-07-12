import time
import random
import logging

# Logger setup
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("AI-Agent-Monitor")

def simulate_ai_agent():
    print("AI Agent starting...")
    while True:
        # Success ya Error randomly select karega
        if random.random() > 0.2:
            logger.info("Successfully processed AI prompt: 'Generate code snippet'")
        else:
            logger.error("Failed to fetch data from Vector Database (Timeout Exception)")
        
        # 3 seconds ka wait taaki dashboard par live movement dikhe
        time.sleep(3)

if __name__ == "__main__":
    simulate_ai_agent()
