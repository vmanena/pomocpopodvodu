import argparse
import json
import re
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

URL = "https://transparentniucty.moneta.cz/api/v1/accountDetail?accountNumber=286290137&reverse=N"
parser = argparse.ArgumentParser()
parser.add_argument("--apply", action="store_true")
args = parser.parse_args()
path = Path(__file__).resolve().parents[1] / "index.html"
html = path.read_text(encoding="utf-8")
amount_pattern = r"(?m)^(\s*const collected = )(\d+(?:\.\d+)?);$"
date_pattern = r'(?m)^(\s*const updated = )"[^"\n]+";$'
matches = list(re.finditer(amount_pattern, html))
if len(matches) != 1 or len(re.findall(date_pattern, html)) != 1:
    raise SystemExit("Unexpected HTML configuration")
old = Decimal(matches[0][2])
try:
    request = Request(URL, headers={"Accept": "application/json", "User-Agent": "pomocpopodvodu.cz balance updater"})
    with urlopen(request, timeout=30) as response:
        data = json.loads(response.read(2_000_000), parse_float=Decimal)
    raw = data["balance"]
    if data["isVisible"] is not True or data["currencyCode"] != 0 or type(raw) not in (int, Decimal):
        raise ValueError()
    balance = Decimal(raw)
    if not balance.is_finite() or balance < old or balance != balance.quantize(Decimal("0.01")):
        raise ValueError()
except Exception:
    raise SystemExit("Bank response unavailable or invalid, or balance decreased; no changes made")
print(f"Verified balance: {balance} CZK")
if not args.apply:
    print("No changes written")
    raise SystemExit(0)
today = datetime.now(ZoneInfo("Europe/Prague"))
date = f"{today.day}. {today.month}. {today.year}, {today.hour}:{today.minute:02d}"
html = re.sub(amount_pattern, lambda m: m[1] + format(balance, "f") + ";", html)
html = re.sub(date_pattern, lambda m: m[1] + '"' + date + '";', html)
path.write_text(html, encoding="utf-8")
