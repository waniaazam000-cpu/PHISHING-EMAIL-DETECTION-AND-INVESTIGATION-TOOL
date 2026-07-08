import re
from email import policy
from email.parser import BytesParser

# Open the email file
with open("sample_email.eml", "rb") as file:
    msg = BytesParser(policy=policy.default).parse(file)

# Extract email information
sender = msg["From"]
receiver = msg["To"]
subject = msg["Subject"]
date = msg["Date"]

# Get email body
body = ""

if msg.is_multipart():
    for part in msg.walk():
        if part.get_content_type() == "text/plain":
            body += part.get_content()
else:
    body = msg.get_content()

# Find URLs
urls = re.findall(r'https?://\S+', body)

# Suspicious keywords
keywords = [
    "urgent",
    "verify",
    "account",
    "password",
    "login",
    "click",
    "suspend"
]

found_keywords = []

for word in keywords:
    if word.lower() in body.lower() or word.lower() in subject.lower():
        found_keywords.append(word)

# Print report
print("=" * 50)
print("PHISHING EMAIL INVESTIGATION REPORT")
print("=" * 50)

print(f"Sender      : {sender}")
print(f"Receiver    : {receiver}")
print(f"Subject     : {subject}")
print(f"Date        : {date}")

print("\nSuspicious URLs:")
if urls:
    for url in urls:
        print("-", url)
else:
    print("No URLs found.")

print("\nSuspicious Keywords:")
if found_keywords:
    for keyword in found_keywords:
        print("-", keyword)
else:
    print("No suspicious keywords found.")

if urls or found_keywords:
    print("\n⚠ WARNING: This email may be a phishing email.")
else:
    print("\n✅ No phishing indicators detected.")