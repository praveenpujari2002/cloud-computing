import time
import requests
import argparse
import logging
import sys

def configure_logger():
    logging.basicConfig(
        level=logging.INFO,
        format='[%(asctime)s] %(levelname)s: %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        handlers=[logging.StreamHandler(sys.stdout)]
    )

def send_heartbeat(server_url, node_id, heartbeat_interval):
    url = f"{server_url}/heartbeat"
    logging.info(f"Starting heartbeat for node '{node_id}' every {heartbeat_interval} seconds.")

    try:
        while True:
            try:
                response = requests.post(url, json={"node_id": node_id})
                if response.status_code == 200:
                    logging.info(f"Heartbeat sent for node '{node_id}'")
                else:
                    logging.warning(f"Unexpected response: {response.status_code} - {response.text}")
            except requests.RequestException as e:
                logging.error(f"Failed to send heartbeat: {e}")

            time.sleep(heartbeat_interval)
    except KeyboardInterrupt:
        logging.info("Heartbeat stopped by user.")

def main():
    parser = argparse.ArgumentParser(description="Node heartbeat sender")
    parser.add_argument("--server", default="http://localhost:5000", help="API server base URL")
    parser.add_argument("--node_id", required=True, help="Unique node_id assigned by the API server")
    parser.add_argument("--interval", type=int, default=7, help="Heartbeat interval in seconds")
    args = parser.parse_args()

    configure_logger()
    send_heartbeat(args.server, args.node_id, args.interval)

if __name__ == "__main__":
    main()
