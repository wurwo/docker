import requests
import time
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

WEB_APP_URL = "http://webapp:5000/"

def check_web_app():
    try:
        response = requests.get(WEB_APP_URL, timeout=2)
        if response.status_code == 200:
            logging.info(f"SUCCESS: Web app responded with: {response.text.strip()}")
        else:
            logging.warning(f"HTTP {response.status_code} from web app")
    except requests.exceptions.RequestException as e:
        logging.error(f"FAIL: Cannot reach web app - {e}")

if __name__ == "__main__":
    logging.info("Client started. Checking web_app every 3 seconds...")
    while True:
        check_web_app()
        time.sleep(3)
