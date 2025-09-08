from datetime import datetime
from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
client = MongoClient(MONGO_URI)
db = client["bug_tracker"]

reports_col = db["reports"]
logs_col = db["logs"]

def add_report(reporter_id, description):
    timestamp = datetime.utcnow().isoformat()

    last_report = reports_col.find_one(sort=[("report_number", -1)])
    last_number = last_report.get("report_number", 0) if last_report else 0
    new_number = last_number + 1

    report = {
        "report_number": new_number,
        "reporter_id": reporter_id,
        "description": description,
        "status": "Pending",
        "last_updated_by": reporter_id,
        "timestamp": timestamp,
    }
    reports_col.insert_one(report)
    return new_number, new_number

def update_report_status(report_number, new_status, updated_by, reason=None):
    report = reports_col.find_one({"report_number": report_number})
    if not report:
        return None

    old_status = report["status"]
    timestamp = datetime.utcnow().isoformat()

    reports_col.update_one(
        {"report_number": report_number},
        {"$set": {"status": new_status, "last_updated_by": updated_by}}
    )

    logs_col.insert_one({
        "report_id": report_number,
        "updated_by": updated_by,
        "old_status": old_status,
        "new_status": new_status,
        "reason": reason or "No reason provided",
        "timestamp": timestamp
    })

    return True

def get_report(report_number):
    return reports_col.find_one({"report_number": report_number})

def get_report_logs(report_number):
    return list(logs_col.find({"report_id": report_number}).sort("timestamp", 1))
