from worker.jobs.email import send_receipts
from worker.jobs import report
import os  # stdlib, not a project file

def run():
    send_receipts()
    report.build_daily_report()
