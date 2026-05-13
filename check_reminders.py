import sqlite3
from datetime import datetime, timedelta

def check_tomorrow_events():
    # 1. Connect to your secure database file
    db_path = 'instance/feedback.db'
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # 2. Calculate tomorrow's date format (Month-Day)
    tomorrow = (datetime.now() + timedelta(days=1)).strftime('%m-%d')
    print(f"Checking database for events matching tomorrow's date ({tomorrow})...\n")

    # 3. Check for Birthdays tomorrow
    cursor.execute("SELECT name, phone FROM customer WHERE strftime('%m-%d', dob) = ?", (tomorrow,))
    birthdays = cursor.fetchall()

    # 4. Check for Anniversaries tomorrow
    cursor.execute("SELECT name, phone FROM customer WHERE strftime('%m-%d', anniversary) = ?", (tomorrow,))
    anniversaries = cursor.fetchall()

    # 5. Display the results
    has_events = False
    
    if birthdays:
        print("🎂 UPCOMING BIRTHDAYS TOMORROW:")
        for name, phone in birthdays:
            print(f"- {name} (Ph: {phone})")
        has_events = True

    if anniversaries:
        print("\n❤️ UPCOMING ANNIVERSARIES TOMORROW:")
        for name, phone in anniversaries:
            print(f"- {name} (Ph: {phone})")
        has_events = True

    if not has_events:
        print("No customer birthdays or anniversaries tomorrow.")

    conn.close()

if __name__ == '__main__':
    check_tomorrow_events()
