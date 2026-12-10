import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser(description="Список оборудования медиастудии")
parser.add_argument("--status", choices=["available", "loaned", "maintenance"])
args = parser.parse_args()
catalog = Path(__file__).with_name("inventory.json")
for item in json.loads(catalog.read_text(encoding="utf-8")):
    if args.status is None or item["status"] == args.status:
        print(f'{item["id"]}  {item["name"]}  {item["status"]}')
