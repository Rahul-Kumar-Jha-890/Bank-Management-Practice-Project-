#THIS FILE IS THE STREAMLIT VERSION.

import streamlit as st
import json
import random
import string
from pathlib import Path

# -----------------------------
# Configuration
# -----------------------------
DATABASE = "data.json"

# -----------------------------
# Load Data
# -----------------------------
if Path(DATABASE).exists():
    try:
        with open(DATABASE, "r") as f:
            data = json.load(f)
    except:
        data = []
else:
    data = []


# -----------------------------
# Helper Functions
# -----------------------------
def update_file():
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)


def generate_account():
    alpha = random.choices(string.ascii_uppercase, k=3)
    num = random.choices(string.digits, k=3)

    acc = alpha + num
    random.shuffle(acc)

    return "".join(acc)


def find_user(acc_no, pin):
    for user in data:
        if (
            user["accountNo"] == acc_no
            and user["pin"] == pin
        ):
            return user
    return None


# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(
    page_title="Bank Management System",
    page_icon="🏦",
    layout="centered"
)

st.title("🏦 Bank Management System")

option = st.sidebar.selectbox(
    "Select Operation",
    [
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Show Details",
        "Update Details",
        "Delete Account"
    ]
)

# =============================
# CREATE ACCOUNT
# =============================
if option == "Create Account":

    st.subheader("Create New Account")

    name = st.text_input("Enter Name")
    age = st.number_input(
        "Enter Age",
        min_value=1,
        step=1
    )
    email = st.text_input("Enter Email")
    pin = st.text_input(
        "Enter 4 Digit PIN",
        type="password"
    )

    if st.button("Create Account"):

        if age < 18:
            st.error(
                "You must be at least 18 years old."
            )

        elif not pin.isdigit() or len(pin) != 4:
            st.error(
                "PIN must contain exactly 4 digits."
            )

        else:

            account = {
                "name": name,
                "age": age,
                "email": email,
                "pin": int(pin),
                "accountNo": generate_account(),
                "balance": 0
            }

            data.append(account)
            update_file()

            st.success(
                "Account Created Successfully!"
            )

            st.write(
                f"Account Number: {account['accountNo']}"
            )

            st.json(account)

# =============================
# DEPOSIT MONEY
# =============================
elif option == "Deposit Money":

    st.subheader("Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.number_input(
        "PIN",
        min_value=0,
        step=1
    )

    amount = st.number_input(
        "Amount",
        min_value=1,
        step=1
    )

    if st.button("Deposit"):

        user = find_user(acc, int(pin))

        if user:

            user["balance"] += amount

            update_file()

            st.success(
                f"₹{amount} deposited successfully."
            )

            st.info(
                f"Current Balance: ₹{user['balance']}"
            )

        else:
            st.error(
                "Invalid Account Number or PIN."
            )

# =============================
# WITHDRAW MONEY
# =============================
elif option == "Withdraw Money":

    st.subheader("Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.number_input(
        "PIN",
        min_value=0,
        step=1
    )

    amount = st.number_input(
        "Amount",
        min_value=1,
        step=1
    )

    if st.button("Withdraw"):

        user = find_user(acc, int(pin))

        if user:

            if amount > user["balance"]:
                st.error(
                    "Insufficient Balance."
                )

            else:

                user["balance"] -= amount

                update_file()

                st.success(
                    f"₹{amount} withdrawn successfully."
                )

                st.info(
                    f"Remaining Balance: ₹{user['balance']}"
                )

        else:
            st.error(
                "Invalid Account Number or PIN."
            )

# =============================
# SHOW DETAILS
# =============================
elif option == "Show Details":

    st.subheader("Account Details")

    acc = st.text_input("Account Number")
    pin = st.number_input(
        "PIN",
        min_value=0,
        step=1
    )

    if st.button("Show Details"):

        user = find_user(acc, int(pin))

        if user:

            display_data = user.copy()
            display_data.pop("pin")

            st.success("Account Found")
            st.json(display_data)

        else:
            st.error(
                "Invalid Account Number or PIN."
            )

# =============================
# UPDATE DETAILS
# =============================
elif option == "Update Details":

    st.subheader("Update Account Details")

    acc = st.text_input("Account Number")
    pin = st.number_input(
        "PIN",
        min_value=0,
        step=1
    )

    if st.button("Load Account"):

        user = find_user(acc, int(pin))

        if user:
            st.session_state["user"] = user
            st.success("Account Loaded")
        else:
            st.error(
                "Invalid Account Number or PIN."
            )

    if "user" in st.session_state:

        user = st.session_state["user"]

        st.write(
            "Leave fields unchanged if you don't want to modify them."
        )

        new_name = st.text_input(
            "New Name",
            value=user["name"]
        )

        new_email = st.text_input(
            "New Email",
            value=user["email"]
        )

        new_pin = st.text_input(
            "New PIN",
            value=str(user["pin"])
        )

        if st.button("Update Details"):

            if (
                not new_pin.isdigit()
                or len(new_pin) != 4
            ):
                st.error(
                    "PIN must contain exactly 4 digits."
                )

            else:

                user["name"] = new_name
                user["email"] = new_email
                user["pin"] = int(new_pin)

                update_file()

                st.success(
                    "Details Updated Successfully."
                )

# =============================
# DELETE ACCOUNT
# =============================
elif option == "Delete Account":

    st.subheader("Delete Account")

    acc = st.text_input("Account Number")
    pin = st.number_input(
        "PIN",
        min_value=0,
        step=1
    )

    confirm = st.checkbox(
        "I understand that this action cannot be undone."
    )

    if st.button("Delete Account"):

        user = find_user(acc, int(pin))

        if not user:
            st.error(
                "Invalid Account Number or PIN."
            )

        elif not confirm:
            st.warning(
                "Please confirm account deletion."
            )

        else:

            data.remove(user)

            update_file()

            st.success(
                "Account Deleted Successfully."
            )