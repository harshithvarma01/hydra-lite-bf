#!/usr/bin/env python3
import hashlib
import time

# UI Colors
RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
RESET = '\033[0m'

def crack_password(target_hash, dictionary_file):
    print(f"\n[*] Attempting to crack hash: {YELLOW}{target_hash}{RESET}")
    print(f"[*] Using dictionary: {dictionary_file}")
    
    start_time = time.time()
    attempts = 0

    try:
        with open(dictionary_file, 'r') as file:
            for line in file:
                # Clean the password from the text file
                password = line.strip()
                # Hash the password from the file to see if it matches the target
                hashed_attempt = hashlib.md5(password.encode()).hexdigest()
                attempts += 1

                if hashed_attempt == target_hash:
                    end_time = time.time()
                    print(f"\n{GREEN}[+] PASSWORD FOUND!{RESET}")
                    print(f"{GREEN}>> {password}{RESET}")
                    print(f"[*] Time: {round(end_time - start_time, 4)} seconds")
                    print(f"[*] Total Attempts: {attempts}")
                    return True
    except FileNotFoundError:
        print(f"{RED}[!] Error: {dictionary_file} not found.{RESET}")
        return False

    print(f"\n{RED}[-] Password not in dictionary.{RESET}")
    return False

def main():
    print(f"{RED}" + "="*40)
    print("      HYDRA-LITE | Hash Cracker")
    print("="*40 + f"{RESET}")

    # Example: This is the MD5 hash for "secretpassword"
    # In a real scenario, you'd get this from a leaked database
    target = "2034f6e32958647fdff75d265b455ebf" 
    
    print(f"Target Hash (MD5): {target}")
    
    choice = input("\nReady to crack? (y/n): ")
    if choice.lower() == 'y':
        crack_password(target, "passwords.txt")
    else:
        print("Exiting...")

if __name__ == "__main__":
    main()