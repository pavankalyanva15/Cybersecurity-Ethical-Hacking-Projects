# 🔐 Cybersecurity Projects

Four Python security tools built as coursework. All use the standard library only, so there's nothing to install.

## Projects

| File | What it does |
|------|--------------|
| `Project1_PasswordAnalyzer.py` | Scores a password 0–100 and gives feedback |
| `Project2_EncryptionTool.py` | Caesar, Base64, XOR, Substitution, Atbash |
| `Project3_PhishingSimulation.py` | 10-question phishing email quiz |
| `Project4_VulnerabilityScanner.py` | Port scanner with risk ratings |

## Requirements

Python 3.6+. On Mac/Linux use `python3`, on Windows use `python`.

## Running

```bash
python Project1_PasswordAnalyzer.py
python Project2_EncryptionTool.py
python Project3_PhishingSimulation.py
python Project4_VulnerabilityScanner.py
```

Project 4 may need admin rights on some systems. It's safe on localhost. Don't scan machines you don't own.

## Project 1 – Password Analyzer

Scores passwords on length, character types, and weak patterns.

Test inputs:
```
123456              → VERY WEAK
Password123         → FAIR
MyP@ssw0rd          → STRONG
Tr0p!cal$un#2024    → VERY STRONG
```

## Project 2 – Encryption Tool

Menu-driven. Five methods:

```
1. Caesar Cipher
2. Base64
3. XOR Cipher
4. Substitution
5. Atbash
6. Exit
```

Example: Caesar, "Hello World", shift 3 → "Khoor Zruog"

## Project 3 – Phishing Quiz

Shows 10 emails. You mark each as phishing or not. It scores you and lists the red flags.

```
Score: 8/10 (80%)
Rating: GOOD
```

## Project 4 – Vulnerability Scanner

```
1. Scan localhost
2. Scan custom IP
3. Scan hostname
4. Common ports only (fast)
5. Full port range (slow)
6. View recommendations
7. Exit
```

Output shows port, service, status, and a SAFE / RISKY / VULNERABLE rating.

## Folder layout for submission

```
Cybersecurity_Projects/
├── README.md
├── Project1_PasswordAnalyzer.py
├── Project1_Test_Results.txt
├── Project2_EncryptionTool.py
├── Project2_Test_Results.txt
├── Project3_PhishingSimulation.py
├── Project3_Quiz_Results.txt
├── Project4_VulnerabilityScanner.py
├── Project4_Scan_Results.txt
└── COMPLETION_SUMMARY.md
```

## Test results

**Project 1**
```
Input: MyP@ssw0rd123
Score: 85/100
Level: STRONG
Status: PASS
```

**Project 2**
```
Method: Caesar Cipher
Original: Hello World
Encrypted: Khoor Zruog
Decrypted: Hello World
Status: PASS
```

**Project 3**
```
Score: 8/10 (80%)
Rating: GOOD
Status: PASS
```

**Project 4**
```
Host: 127.0.0.1
Ports scanned: 1-1000
Open ports: 2
Vulnerable ports: 0
Status: PASS
```

## Troubleshooting

**python not found** – try `python3` or check `python --version`.

**ModuleNotFoundError** – shouldn't happen; everything is stdlib. Check you're running the right file.

**Permission denied on Project 4** – run as Administrator (Windows) or with `sudo` (Mac/Linux).

**No open ports found** – that's fine, it means nothing obvious is exposed. Try option 4.

## Notes

These are learning projects. Don't run Project 4 against systems you don't own. Unauthorized port scanning is illegal in many places.