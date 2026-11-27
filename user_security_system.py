# CyberGuard v1.0 - Personal Security Monitoring System
# Educational project only. Not a real security tool.

MAX_ATTEMPTS = 5  # stop asking for login after this many failed tries


# ---------- 1. WELCOME TEXT ----------
def welcome():
    print("=" * 50)
    print("   Welcome to CyberGuard v1.0")
    print("   Personal Security Monitoring System")
    print("=" * 50)
    print("Note: use a SAMPLE password only, never a real one.\n")


# ---------- 2. USER INFORMATION COLLECTION ----------
def collect_info():
    username = input("Enter username: ").strip()
    email = input("Enter email: ").strip()
    password = input("Enter password: ")

    # Age must be a whole number, so keep asking until it is
    while True:
        age_text = input("Enter age: ").strip()
        if age_text.isdigit():
            age = int(age_text)
            break
        print("Please enter age as a whole number (e.g. 25).")

    ip_address = input("Enter IP address: ").strip()

    # Status must be Active or Inactive
    while True:
        status = input("Enter account status (Active/Inactive): ").strip().capitalize()
        if status in ("Active", "Inactive"):
            break
        print("Please type Active or Inactive.")

    return username, email, password, age, ip_address, status


# ---------- 3. SECURITY THREAT DETECTION ----------
def detect_threat(status, failed_attempts):
    # Order matters: the most serious condition is checked first.
    if failed_attempts >= 5:
        return "Critical warning: Possible brute-force attack", "HIGH"
    elif status == "Inactive":
        return "Account Inactive", "MEDIUM"
    elif 1 <= failed_attempts <= 4:
        return "Low Security Alert", "LOW"
    else:  # Active account, no failed attempts
        return "Low threat, no action required", "LOW"


# ---------- 4. PASSWORD STRENGTH CHECKER ----------
def check_password_strength(password):
    length = len(password)
    if length < 8:
        return "WEAK"
    elif length <= 11:
        return "MODERATE"
    else:
        return "STRONG"


# ---------- 5. SECURITY ANALYST REPORT ----------
def get_recommendation(threat_level, strength):
    if threat_level == "HIGH":
        return "Lock the account, reset the password and investigate the IP address."
    if threat_level == "MEDIUM":
        return "Review the account and reactivate it only if the owner is verified."
    if strength == "WEAK":
        return "Change to a longer password (12+ characters)."
    if strength == "MODERATE":
        return "Consider a longer password (12+ characters) for better security."
    return "No action required. Keep monitoring."


def print_report(username, email, password, age, ip_address, status, failed_attempts):
    strength = check_password_strength(password)
    threat_message, threat_level = detect_threat(status, failed_attempts)
    recommendation = get_recommendation(threat_level, strength)

    print("\n" + "=" * 50)
    print("         SECURITY ANALYST REPORT")
    print("=" * 50)

    print("\n--- User Information ---")
    print(f"Username        : {username}")
    print(f"Email           : {email}")
    print(f"Password        : {'*' * len(password)}")  # never show the real password
    print(f"Age             : {age}")
    print(f"IP Address      : {ip_address}")
    print(f"Account Status  : {status}")

    print("\n--- Security Analysis ---")
    print(f"Password Length   : {len(password)} characters")
    print(f"Password Strength : {strength}")
    print(f"Failed Logins     : {failed_attempts}")

    print("\n--- Threat Detection ---")
    print(f"Result: {threat_message}")

    print("\n--- Final Threat Level ---")
    print(threat_level)

    print("\n--- Recommendation ---")
    print(recommendation)
    print("=" * 50)


# ---------- 6. LOGIN PROCESS ----------
def login(username, password):
    """Returns (success, failed_attempts)."""
    failed_attempts = 0
    print("\n--- Login ---")

    while failed_attempts < MAX_ATTEMPTS:
        entered_user = input("Username: ").strip()
        entered_pass = input("Password: ")

        user_ok = entered_user == username
        pass_ok = entered_pass == password

        if user_ok and pass_ok:
            print("Login Successful")
            return True, failed_attempts

        # Specific error message
        if not user_ok and not pass_ok:
            print("Wrong Username and Wrong Password")
        elif not user_ok:
            print("Wrong Username")
        else:
            print("Wrong Password")

        failed_attempts += 1
        print("Failed attempts: " + "|" * failed_attempts)  # one stroke per failure

    print(f"\nToo many failed attempts ({MAX_ATTEMPTS}). Login blocked.")
    return False, failed_attempts


# ---------- MAIN PROGRAM ----------
def main():
    welcome()
    username, email, password, age, ip_address, status = collect_info()

    success, failed_attempts = login(username, password)

    # Report is shown after a successful login, or after a lockout
    print_report(username, email, password, age, ip_address, status, failed_attempts)


if __name__ == "__main__":
    main()
