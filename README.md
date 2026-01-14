# Gmail to Google Sheets Automation

## 🔍 Project Overview

This project is a **Python-based automation system** that connects to the **Gmail API** and **Google Sheets API** using **OAuth 2.0**. It reads **real unread emails** from a Gmail inbox, extracts useful information, and appends them as rows in a Google Sheet.

Each email is logged with:

* **From** – sender email address
* **Subject** – email subject line
* **Date** – received date & time
* **Content** – plain-text email body

The system is designed to be **idempotent**, meaning it can be safely re-run without creating duplicate rows.

---

##  Architecture

```
┌─────────────┐
│   Gmail     │
│ (Unread)    │
└─────┬───────┘
      │ Gmail API (OAuth 2.0)
      ▼
┌─────────────┐
│ Email       │
│ Parser      │
│ (From, Subj,│
│ Date, Body) │
└─────┬───────┘
      │
      ▼
┌─────────────┐
│ State Store │  ← processed_ids.json
└─────┬───────┘
      │
      ▼
┌─────────────┐
│ Google      │
│ Sheets API  |
│ (Append)    │
└─────────────┘
```



## ⚙️ Step-by-Step Setup Instructions

### 1️⃣ Prerequisites

* Python 3.9+
* A Gmail account
* Google Cloud account

### 2️⃣ Clone Repository

```bash
git clone <your-repo-url>
cd gmail-to-sheets
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Google Cloud Configuration

1. Create a project in **Google Cloud Console**
2. Enable:

   * Gmail API
   * Google Sheets API
3. Configure **OAuth Consent Screen** (External)
4. Add scopes:

   * [https://www.googleapis.com/auth/gmail.modify](https://www.googleapis.com/auth/gmail.modify)
   * [https://www.googleapis.com/auth/spreadsheets](https://www.googleapis.com/auth/spreadsheets)
5. Add your Gmail ID as a **Test User**
6. Create **OAuth Client ID (Desktop App)** and download `credentials.json`

Place it here:

```
credentials/credentials.json
```

### 5️⃣ Google Sheet Setup

* Create a Google Sheet
* Rename the tab to: **Email**
* Add headers in Row 1:

```
From | Subject | Date | Content
```

* Copy the Spreadsheet ID into `config.py`

### 6️⃣ Run the Script

```bash
python -m src.main
```

On first run, a browser window will open for OAuth authorization.

---

## 🔐 OAuth Flow Used

* **OAuth 2.0 Installed App Flow**
* User authenticates via browser
* Access & refresh tokens stored locally in `token.json`
* Tokens are refreshed automatically when expired

> Service accounts are **not used**, as Gmail API does not allow them.

---

##  Duplicate Prevention Logic

* Each Gmail message has a unique `message.id`
* After processing an email, its ID is stored in:

```
processed_ids.json
```

* On subsequent runs, emails whose IDs already exist are skipped

This ensures:

* No duplicate rows in Google Sheets
* Safe re-runs of the script

---

##  State Persistence Method

State is persisted using a local JSON file:

```
processed_ids.json
```

**Why this approach?**

* Simple and lightweight
* Persists across script runs
* Independent of Google Sheets row count
* Easy to explain and debug

---


## 🚧 Challenges Faced & Solutions

### 🔴 Challenge: Google Sheets "Unable to parse range" Error

**Cause:**

* Google Sheets introduced a new **Tables** UI
* Strict A1 ranges like `Sheet!A:D` failed

**Solution:**

* Anchored append range to a starting cell:

```
Email!A1
```

This works reliably across normal sheets and tables.

---

### 🔴 Challenge: Very Long Email Content

**Cause:**

* Google Sheets has a 50,000 character cell limit

**Solution:**

* Truncated email body to a safe length
* Added `[Content truncated]` indicator

---

## ⚠️ Limitations

* Attachments and images are not stored
* HTML formatting is not preserved
* Local JSON state file is not suitable for distributed systems
* Script processes only unread emails

---

## 📸 Proof of Execution

Screenshots are provided in the `/proof` folder:

* Gmail inbox showing unread → read emails
* Google Sheet with populated rows
* OAuth consent / success screen

---

## 👤 Author

**Debanjan Mondal**

---

##  Conclusion

This project demonstrates real-world API integration, OAuth handling, idempotent design, and defensive programming. It is robust, re-runnable, and aligned with industry best practices.
