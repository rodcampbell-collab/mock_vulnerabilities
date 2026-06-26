import sys

# Simulated Data Matrix (Database at Rest)
users_database = {
    "alice": {"balance": 500, "role": "user"},
    "bob": {"balance": 20, "role": "user"}
}

# --- VULNERABILITY 1: Hardcoded Master Credentials ---
ADMIN_MASTER_KEY = "SuperSecretAdmin2026!"

def login_portal():
    print("=== SECURE ACCOUNT MANAGEMENT PORTAL ===")
    username = input("Enter Username (or Admin Key): ").strip()
    
    # Flawed logic: Allowing a backdoor bypass using a hardcoded secret string
    if username == ADMIN_MASTER_KEY:
        print("\n[!] EMERGENCY BACKDOOR ACCESS GRANTED.")
        admin_dashboard()
        return

    if username in users_database:
        user_session(username)
    else:
        print("User not found.")

def user_session(username):
    while True:
        print(f"\nWelcome {username.capitalize()} | Balance: ${users_database[username]['balance']}")
        print("1. Withdraw Funds")
        print("2. Logout")
        choice = input("Select option: ")
        
        if choice == "1":
            # --- VULNERABILITY 2: Flawed Input Validation Logic ---
            amount_str = input("Enter amount to withdraw: ")
            amount = int(amount_str) # Conversion without validation bounds
            
            # Flawed boundary check: It ensures the user doesn't withdraw more than they have,
            # but it fails to check if the input is a positive number!
            if amount > users_database[username]['balance']:
                print("Insufficient funds!")
            else:
                users_database[username]['balance'] -= amount
                print(f"Successfully withdrew ${amount}.")
        elif choice == "2":
            break

def admin_dashboard():
    print("\n--- ADMINISTRATIVE ROOT CONSOLE ---")
    print("Master System Status: OPERATIONAL")
    print("Current User Database Memory Dump:")
    print(users_database)

if __name__ == "__main__":
    login_portal()
