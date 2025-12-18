import re

log = """
User: mohamad_92, Age: 27, Email: mohamad92@test.com, Phone: 123-456-7890
User: sara, Age: 5, Email: sara@test, Phone: 987-654-3210
User: john_doe99, Age: 34, Email: john99@gmail.com, Phone: 555-555-5555
User: invalid-user!, Age: 44, Email: bad@email.com, Phone: 111-222-3333
"""

username_pattern = r"User:\s*([a-zA-Z0-9_]{3,})"
age_pattern = r"Age:\s*(1[89]|[2-9]\d)"
email_pattern = r"Email:\s*([a-zA-Z0-9._]+@[a-zA-Z0-9]+\.com)"
phone_pattern = r"Phone:\s*(\d{3}-\d{3}-\d{4})"

usernames = re.findall(username_pattern, log)
print(usernames)

ages = re.findall(age_pattern, log)
print(ages)

emails = re.findall(email_pattern, log)
print(emails)

log = re.sub(
    r"Email:\s*(?![a-zA-Z0-9._]+@[a-zA-Z0-9]+\.com)[^\s,]+",
    "Email: [INVALID_EMAIL]",
    log
)
print(log)

phones = re.findall(phone_pattern, log)
print(phones)
