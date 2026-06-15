from datetime import datetime

print("=" * 50)
print("MINI AI SOC INCIDENT REPORT")
print("=" * 50)

print("Time:", datetime.now())

print("""
Alert Type : Privilege Escalation

Description:
A user successfully obtained root privileges
through sudo.

Risk:
Medium

Possible Causes:
- System administration
- Software installation
- Unauthorized privilege escalation

Recommended Actions:
- Verify user activity
- Review command history
- Monitor repeated occurrences
""")
