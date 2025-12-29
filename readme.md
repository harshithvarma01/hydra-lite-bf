# HYDRA-LITE 🐉 | Password Hash Cracker

A lightweight Python-based cybersecurity tool designed to demonstrate the mechanics of **Dictionary Attacks** and the vulnerabilities of weak hashing algorithms.



## 🛡️ Project Overview
HYDRA-LITE simulates how an attacker would attempt to "reverse" a password if they gained access to a database of hashed credentials. It compares a target MD5 hash against a list of common passwords to find a match.

### 🔑 Security Concepts Covered:
- **One-Way Hashing:** Understanding that passwords shouldn't be stored in plain text.
- **Dictionary Attacks:** Demonstrating why simple, common passwords provide zero security.
- **Computational Speed:** Observing how quickly a machine can process thousands of hashes per second.

---

## 🚀 Getting Started

### 1. Prerequisites
- **Python 3.x** (Uses built-in `hashlib` and `time` libraries).
- No external pip packages are required for the base version.

### 2. Installation
Clone the repository to your local machine:
```bash
git clone https://github.com/harshithvarma01/hydra-lite-bf.git
cd hydra-lite
```
Change the .txt file as what passwords you have and this is a simple bruteforce attack.