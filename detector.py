import subprocess

logs = subprocess.check_output(
    ["sudo", "journalctl", "-n", "100", "--no-pager"],
    text=True
)

for line in logs.splitlines():

    if "session opened for user root" in line:
        print("\n[ALERT]")
        print("Type: Privilege Escalation")
        print("Severity: Medium")
        print("Event:", line)

    elif "session closed for user root" in line:
        print("\n[INFO]")
        print("Type: Root Session Closed")
        print("Event:", line)
