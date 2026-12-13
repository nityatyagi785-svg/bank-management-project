import json
import random
import string
from pathlib import Path


class Bank:

    database = Path(__file__).with_name("data.json")

    def __init__(self):
        self.data = self.load_data()

    # Load existing data
    def load_data(self):

        if not self.database.exists():
            self.database.write_text("[]")

        try:
            with open(self.database, "r") as fs:
                return json.load(fs)

        except (json.JSONDecodeError, OSError):
            return []

    # Save data
    def update_data(self):

        with open(self.database, "w") as fs:
            json.dump(self.data, fs, indent=4)

    # Generate unique account number
    def account_generate(self):

        while True:

            alpha = random.choices(string.ascii_letters, k=3)
            num = random.choices(string.digits, k=3)
            spchar = random.choices("!@#$%^&*", k=1)

            account = alpha + num + spchar
            random.shuffle(account)

            account = "".join(account)

            if not any(
                user["accountNo."] == account
                for user in self.data
            ):
                return account

    # Create account
    def Createaccount(self, name, age, email, pin):

        if not name.strip() or not email.strip():
            raise ValueError("Name and email are required.")

        if age < 18:
            raise ValueError("You must be at least 18 years old.")

        if not pin.isdigit() or len(pin) != 4:
            raise ValueError("PIN must contain exactly 4 digits.")

        if "@" not in email or "." not in email:
            raise ValueError("Enter a valid email address.")

        info = {
            "name": name.strip(),
            "age": age,
            "email": email.strip(),
            "pin": pin,
            "accountNo.": self.account_generate(),
            "balance": 0
        }

        self.data.append(info)
        self.update_data()

        return info

    # Authenticate user
    def authenticate(self, accnumber, pin):

        for user in self.data:

            if (
                user["accountNo."] == accnumber
                and str(user["pin"]) == str(pin)
            ):
                return user

        return None

    # Deposit money
    def depositmoney(self, user, amount):

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        if amount > 10000:
            raise ValueError("Maximum deposit limit is ₹10,000.")

        user["balance"] += amount

        self.update_data()

        return user["balance"]

    # Withdraw money
    def withdrawmoney(self, user, amount):

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        if user["balance"] < amount:
            raise ValueError("Insufficient account balance.")

        user["balance"] -= amount

        self.update_data()

        return user["balance"]

    # Show account details
    def showdetails(self, user):

        return {
            "name": user["name"],
            "age": user["age"],
            "email": user["email"],
            "accountNo.": user["accountNo."],
            "balance": user["balance"]
        }

    # Update account details
    def updatedetails(
        self, user, name, email, new_pin=""
    ):

        if not name.strip() or not email.strip():
            raise ValueError("Name and email cannot be empty.")

        if "@" not in email or "." not in email:
            raise ValueError("Enter a valid email address.")

        if new_pin and (
            not new_pin.isdigit() or len(new_pin) != 4
        ):
            raise ValueError("New PIN must contain exactly 4 digits.")

        user["name"] = name.strip()
        user["email"] = email.strip()

        if new_pin:
            user["pin"] = new_pin

        self.update_data()

    # Delete account
    def Delete(self, user):

        self.data.remove(user)

        self.update_data()

        return True
