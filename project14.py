## log file analyzer

from datetime import datetime

class LogManager:
    def __init__(self, filename="logs.txt"):
        self.filename = filename

    # Add log entry
    def add_log(self, message):
        try:
            with open(self.filename, "a") as file:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                file.write(f"[{timestamp}] {message}\n")
            print("Log added successfully!")
        except Exception as e:
            print("Error:", e)

    # View all logs
    def view_logs(self):
        try:
            with open(self.filename, "r") as file:
                logs = file.readlines()

                if not logs:
                    print("No logs found.")
                    return

                print("\n------ ALL LOGS ------")
                for log in logs:
                    print(log.strip())

        except FileNotFoundError:
            print("Log file does not exist.")

    # Search log
    def search_log(self, keyword):
        try:
            found = False
            with open(self.filename, "r") as file:
                for log in file:
                    if keyword.lower() in log.lower():
                        print(log.strip())
                        found = True

            if not found:
                print("No matching logs found.")

        except FileNotFoundError:
            print("Log file does not exist.")

    # Delete all logs
    def clear_logs(self):
        with open(self.filename, "w") as file:
            pass
        print("All logs deleted successfully!")


# Main Program
def main():
    manager = LogManager()

    while True:
        print("\n===== LOG FILE MANAGER =====")
        print("1. Add Log")
        print("2. View Logs")
        print("3. Search Log")
        print("4. Clear Logs")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            msg = input("Enter log message: ")
            manager.add_log(msg)

        elif choice == "2":
            manager.view_logs()

        elif choice == "3":
            keyword = input("Enter keyword to search: ")
            manager.search_log(keyword)

        elif choice == "4":
            manager.clear_logs()

        elif choice == "5":
            print("Exiting...")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()