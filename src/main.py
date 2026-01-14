import json
import os
from src.gmail_service import (
    get_gmail_service,
    fetch_unread_messages,
    get_message_detail,
    mark_as_read
)
from src.email_parser import parse_message
from src.sheets_service import append_row

PROCESSED_FILE = "processed_ids.json"


def load_processed_ids():
    if os.path.exists(PROCESSED_FILE):
        with open(PROCESSED_FILE, "r") as f:
            return set(json.load(f))
    return set()


def save_processed_ids(processed_ids):
    with open(PROCESSED_FILE, "w") as f:
        json.dump(list(processed_ids), f)


def main():
    gmail_service = get_gmail_service()
    processed_ids = load_processed_ids()

    messages = fetch_unread_messages(gmail_service)
    print(f"Unread emails found: {len(messages)}")

    new_count = 0

    for msg in messages:
        msg_id = msg["id"]

        if msg_id in processed_ids:
            continue

        message = get_message_detail(gmail_service, msg_id)
        sender, subject, date, body = parse_message(message)

        append_row([sender, subject, date, body])
        mark_as_read(gmail_service, msg_id)

        processed_ids.add(msg_id)
        new_count += 1
        print(f"Logged: {subject}")

    save_processed_ids(processed_ids)

    print(f"\n New emails added: {new_count}")
    print(" Safe to re-run (no duplicates)")


if __name__ == "__main__":
    main()
