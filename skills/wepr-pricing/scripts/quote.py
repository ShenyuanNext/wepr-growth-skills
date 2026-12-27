"""Read a local JSON quote, output a reconciliation without editing input."""
import json
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

def number(x):
    d = Decimal(str(x))
    if not d.is_finite() or d < 0:
        raise ValueError("expected a finite nonnegative amount")
    return d

def cents(d):
    return d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def calculate(data):
    if not data["items"] or not data["currency"].strip():
        raise ValueError("currency and items required")
    lines = []
    for item in data["items"]:
        periods = item["periods"]
        if type(periods) is not int or periods < 1:
            raise ValueError("positive integer periods required")
        gross = number(item["price"]) * number(item["quantity"]) * periods
        discount = number(item.get("discount", 0))
        if discount > gross:
            raise ValueError("discount exceeds line total")
        lines.append({"item": item["item"], "net": cents(gross - discount)})
    net = sum(row["net"] for row in lines)
    rate = number(data.get("tax_rate", 0))
    if rate > 1:
        raise ValueError("tax_rate must be a fraction")
    tax = cents(net * rate)
    out = dict(currency=data["currency"], lines=lines, net=net, tax=tax, total=net + tax)
    if "budget" in data:
        out["remaining"] = cents(number(data["budget"]) - net - tax)
    return out

if __name__ == "__main__":
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"), parse_float=Decimal)
    print(json.dumps(calculate(data), ensure_ascii=False, default=str))
