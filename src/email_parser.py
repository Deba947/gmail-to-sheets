import base64
from email.utils import parsedate_to_datetime


def extract_headers(headers):
    return {h["name"].lower(): h["value"] for h in headers}


def extract_body(payload):
    body = ""

    if "parts" in payload:
        for part in payload["parts"]:
            if part.get("mimeType") == "text/plain" and "data" in part.get("body", {}):
                body = base64.urlsafe_b64decode(
                    part["body"]["data"]
                ).decode("utf-8", errors="ignore")
                break
    else:
        if payload.get("mimeType") == "text/plain" and "data" in payload.get("body", {}):
            body = base64.urlsafe_b64decode(
                payload["body"]["data"]
            ).decode("utf-8", errors="ignore")

    return body


def parse_message(message, max_length=10000):
    payload = message["payload"]
    headers = extract_headers(payload["headers"])

    sender = headers.get("from", "")
    subject = headers.get("subject", "")
    date_raw = headers.get("date", "")

    try:
        date = parsedate_to_datetime(date_raw).strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        date = date_raw

    body = extract_body(payload)

    if not body.strip():
        body = "[No plain text content – email may contain images or HTML]"

    body = " ".join(body.split())

    if len(body) > max_length:
        body = body[:max_length] + " ... [Content truncated]"

    return sender, subject, date, body
