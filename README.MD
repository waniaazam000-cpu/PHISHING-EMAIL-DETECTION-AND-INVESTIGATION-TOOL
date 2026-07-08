# Phishing Email Detection and Investigation Tool

## Project Description

This project is a Python-based Phishing Email Detection and Investigation Tool designed to analyze suspicious email files. The program extracts important email information, identifies phishing indicators, detects suspicious keywords, extracts URLs, and helps users understand whether an email may be malicious.

---

## Features

- Analyze email (.eml) files
- Extract sender information
- Extract receiver information
- Display email subject
- Display email date
- Extract URLs from email content
- Detect suspicious phishing keywords
- Display phishing warning message
- Generate an investigation report

---

## Tools Used

- Python 3
- Visual Studio Code
- Email Parser Library
- Regular Expressions (re)
- GitHub

---

## Requirements

- Python 3.x

Install the required libraries:

```bash
py -m pip install requests
py -m pip install beautifulsoup4
```

---

## Project Files

```
Phishing-Email-Investigation/
│── analyzer.py
│── sample_email.eml
│── README.md
│── requirements.txt
```

---

## How to Run

1. Open the project in Visual Studio Code.
2. Open the terminal.
3. Run the following command:

```bash
py analyzer.py
```

4. The program will analyze the email and display the investigation report.

---

## Output

The program displays:

- Sender Email Address
- Receiver Email Address
- Email Subject
- Email Date
- Suspicious URLs
- Suspicious Keywords
- Phishing Warning Message
- Risk Analysis

---

## Learning Outcomes

After completing this project, I learned:

- Email Forensics
- Phishing Email Investigation
- URL Extraction
- Python Programming
- Email Parsing
- Cybersecurity Investigation
- GitHub Project Documentation

---

## Future Improvements

- Analyze email headers
- Scan URLs using VirusTotal API
- Detect malicious attachments
- Export investigation report as PDF
- Build a graphical user interface (GUI)

---

## Author

**Name:** Wania Azam

Cybersecurity & Digital Forensics Student

---

## License

This project is created for educational purposes only.