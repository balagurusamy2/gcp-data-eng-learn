import json

import functions_framework


def log(severity, message, bucket, name):
    # Cloud Logging reads one JSON object per line as a structured entry.
    entry = {"severity": severity, "message": message, "bucket": bucket, "object": name}
    print(json.dumps(entry), flush=True)


@functions_framework.cloud_event
def on_object(event):
    data = event.data if isinstance(event.data, dict) else {}
    bucket, name = data.get("bucket"), data.get("name")
    if not bucket or not name:
        # Returning normally acknowledges the event; raising would redeliver it.
        log("ERROR", "event without bucket or object name", bucket, name)
        return
    log("INFO", "object received", bucket, name)
