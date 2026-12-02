# Pre-defined system variables
CORRECT_PIN = 1234
current_balance = 1000.00

# Taking user inputs
user_pin = int(input("Enter your 4-digit PIN: "))
withdrawal_amount = float(input("Enter the amount to withdraw: $"))

# --- YOUR CODE GOES HERE ---
# Step 1: Check if user_pin matches CORRECT_PIN
if user_pin != CORRECT_PIN:
    print("Access Denied: Invalid PIN")
else:
    # Step 2: Check if withdrawal_amount is within the $500 limit
    if withdrawal_amount > 500:
        print("Transaction Denied: Exceeds single withdrawal limit ($500)")
    # Step 3: Check if account has sufficient funds
    elif withdrawal_amount > current_balance:
        print("Transaction Denied: Insufficient funds")
    # Step 4: If all pass, update balance and print success
    else:
        current_balance -= withdrawal_amount
        print("Transaction Successful!")
        print(f"Remaining Balance: ${current_balance:.2f}")
# ---------------------------


    