from datetime import datetime

print("=== Keylogger Simulator (Educational Use Only) ===")
print("This program records ONLY text you intentionally enter.")
print("Type 'exit' to stop.\n")

log_file = "log.txt"

while True:
    text = input("Enter text: ")

    if text.lower() == "exit":
        print("\nLogging stopped.")
        print("Log file created:", log_file)
        break

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(log_file, "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {text}\n")

    print("Saved to log.txt\n")