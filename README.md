# 📋 Hospitality CRM & Cross-Device Event Automation Pipeline

A customized, localized customer relationship management (CRM) application designed to optimize data ingestion, maintain privacy, and automate community-centric event reminders.

## 🌟 The Real-World Inspiration & Business Case
**Monkey Temple** is an established restaurant in Hammersmith with a deep 15-year history. It operates less as a transactional business and more as a community institution. Regular patrons who came in as children are now returning with their own families. The owner maintains a deep personal bond with these generations, often treating them like family members.

To honor these relationships, the restaurant traditionally celebrates customer birthdays and anniversaries by offering complimentary desserts on the house, reinforcing a welcoming, family-oriented atmosphere.

### The Problem
At the end of every exhausting shift, the owner manually cross-referenced paper feedback forms, typing details line-by-line into a monolithic Excel spreadsheet. Searching for upcoming dates or tracking families was slow, repetitive, and mentally taxing. 

### The Solution: Human-Centric System Design
As a student and colleague, I analyzed the owner's daily routine: he wakes up early, drops his children off at school, and spends his quiet morning hours checking his phone and MacBook at home before heading into the restaurant kitchen. 

I engineered this system to fit perfectly into his existing lifestyle. It digitizes data entry at closing time, and automatically sends tomorrow's milestone alerts straight to his iPhone screen during his peaceful morning routine at home. Even after my time at Monkey Temple ends, this legacy tool will remain to support their community.

## 🛠️ Tech Stack & System Architecture

* **Backend Engine:** Python 3 with Flask web framework.
* **Storage Layer:** SQLite relational engine mapped via Flask-SQLAlchemy ORM.
* **Data Pipelines:** Pandas and OpenPyXL for bulk Excel importing, parsing, and exporting.
* **Networking & Automation:** SSH network protocol, Bash scripting, and Apple iOS Shortcuts framework.
* **Deployment Security:** Local Git version control backed up via hardware-bound ED25519 SSH Cryptographic Keys.

## ⚙️ Core Application Modules

### 1. The Data Entry Portal & Lifecycle Management (CRUD)
* **Local Ingestion Form:** A lightweight, offline-first interface designed to quickly digitize paper feedback sheets (Name, Phone, Address, DOB, Anniversary) without relying on external internet CDNs.
* **Secure Manager Dashboard:** A hidden panel protected by a custom server-side passcode gate (`/manager`). It renders relational database rows cleanly into an administrative browser table, complete with row deletion safety switches.
* **Spreadsheet Portability Engine:** Built two-way Excel integration. With one click, managers can download the database into an offline `.xlsx` spreadsheet for external business use, or drop an existing Excel roster to bulk-import hundreds of customer files instantly.

### 2. Subnet Automation Pipeline (The Morning Alerts)
* **Query Utility:** An independent script (`check_reminders.py`) that queries the SQLite database, checks tomorrow's calendar date, and extracts matching customer profiles.
* **Cross-Device Handshake:** Configured a secure **SSH tunnel connection** over the local network subnet. Every morning at 09:00 AM, while the owner is relaxing with his devices, his iPhone automatically triggers an automated handshake with his MacBook, executes the script, and pushes the names of celebrating customers directly onto his phone screen as a native drop-down notification banner.

### 3. Data Privacy & Compliance Safeguards
* **Zero-Cloud Leakage Policy:** Because this system houses private neighborhood names, telephone numbers, and residential addresses, a rigorous `.gitignore` architecture block was deployed. The core database file (`feedback.db`) is locked permanently to local physical hardware, ensuring confidential client data can never be pushed to public cloud hosting platforms.
