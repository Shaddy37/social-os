from worker.common.db import fetch_orders
from worker.common.money import format_cents

def build_daily_report():
    total = sum(o["cents"] for o in fetch_orders())
    return format_cents(total)
