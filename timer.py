import sys
import csv, os
import time
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    filename="timer.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def start_session(minutes):
    
    total_seconds = minutes * 60
    logging.info(f"Starting session for {minutes} minutes")
    print(f"Starting a {minutes} minutes session. Focus Up!")

    try:
    
        for seconds_left in range(total_seconds, 0, -1):
            # convert raw seconds into MM:SS format
            min = seconds_left // 60
            secs = seconds_left % 60
            # \r rewrite the same line insteadof printing a new one
            print(f"{min:02d}:{secs:02d}", end="\r")
            time.sleep(1)

        log_session(minutes)
        logging.info(f"Session completed successfully: {minutes} minutes")
        print("Session done! Good work.         ")

        
    except KeyboardInterrupt:
        # don't  log if user interrupted the session because it was not completed
        logging.warning("Session interrupted by user (KeyboardInterrupt)")
        print("\nsession interrupted. progress not logged...")

def log_session(minutes):
    # only write header row if file is being created for the first time
    file_exists = os.path.exists("sessions.csv")

    with open("sessions.csv", "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["date", "minutes"])
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M"), minutes])
    print("Session logged!")

def show_history():
    if not os.path.exists("sessions.csv"):
        print("No sessions logged yet")
        return

    with open("sessions.csv", "r") as file:
        # load all rows into memory so we can iterate multiple times
        reader = csv.reader(file)
        rows = list(reader)

    if len(rows) <= 1:
        print("No sessions logged yet")
        return
    
    print(f"\nDate                Minutes")
    print("-" * 30)

    total = 0 
    for row in rows[1:]: # skip header row
        if len(row) >= 2:
            try:
                minutes = int(row[1])
                if minutes > 0:  # only count valid positive sessions
                    print(f"{row[0]:<20} {minutes}")
                    total += minutes
            except ValueError:
                continue  # skip invalid rows

    print("-"*30)
    hours = total // 60
    mins = total % 60
    if hours > 0:
        print(f"Total study time: {hours} hours {mins} minutes\n")
    else:
        print(f"Total study time: {mins} minutes\n")



def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("python timer.py start <minutes>")
        print("python timer.py history")
        return

    command = sys.argv[1]

    if command == "start":
        if len(sys.argv) < 3:
            print("Please provide minutes. Example: python timer.py start 25")
            return
        
        try:
            minutes = int(sys.argv[2])
        except ValueError:
            error_msg = f"Invalid input for minutes: '{sys.argv[2]}'"
            logging.error(error_msg)
            print(f"'{sys.argv[2]}' is not a valid number. Example: python timer.py start 25")
            return
        
        if minutes <= 0:
            print("Minutes must be a positive number")
            return
        
        start_session(minutes)
    elif command == "history":
        logging.info("Viewing session history")
        show_history()
    else:
        print(f"Unknown command: {command}")
        print("Try: start or history")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        logging.critical(f"Unhandled exception: {e}", exc_info=True)
        print("An unexpected error occurred. Check timer.log for details.")