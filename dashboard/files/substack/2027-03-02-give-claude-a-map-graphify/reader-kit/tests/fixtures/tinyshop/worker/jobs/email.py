from ..common.db import fetch_orders
from ..common.money import format_cents

def send_receipts():
    for o in fetch_orders():
        print("receipt", format_cents(o["cents"]))
