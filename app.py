import streamlit as st
import json
import random
import string
from pathlib import Path

class Bank:
    database = 'data.json'
    data = []  # Dummy data

    if Path(database).exists():
        with open(database) as fs:
            try:
                data = json.load(fs)
            except json.JSONDecodeError:
                data = []
    else:
        data = []

    @classmethod
    def updatemethod(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def generateAccount(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*", k=2)
        acc_id = alpha + num + spchar
        random.shuffle(acc_id)
        return "".join(acc_id)

    @classmethod
    def generateIFSC(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        ifsc = alpha + num
        random.shuffle(ifsc)
        return "".join(ifsc)

    @classmethod
    def createAccount(cls, name, age, number, pin):
        info = {
            "name": name,
            "Age": age,
            "number": number,
            "ifsc": Bank.generateIFSC(),
            "pin": pin,
            "AccountNo.": Bank.generateAccount(),
            "Balance": 0,
        }
        if info['Age'] < 18 or len(str(info['pin'])) != 4:
            return None
        else:
            Bank.data.append(info)
            Bank.updatemethod()
            return info

    @classmethod
    def depositMoney(cls, acc, pin, amount):
        user_data = [i for i in Bank.data if i["AccountNo."] == acc and i["pin"] == pin]
        if not user_data:
            return "No user data present"
        if amount > 10000:
            return "Amount greater than 10,000 can't be deposited!"
        user_data[0]["Balance"] += amount
        Bank.updatemethod()
        return f"Amount {amount} credited successfully!"

    @classmethod
    def withdrawMoney(cls, acc, pin, amount):
        user_data = [i for i in Bank.data if i["AccountNo."] == acc and i["pin"] == pin]
        if not user_data:
            return "No user data present"
        if amount > 10000:
            return "Amount greater than 10,000 can't be withdrawn!"
        if user_data[0]["Balance"] < amount:
            return "Insufficient Fund"
        user_data[0]["Balance"] -= amount
        Bank.updatemethod()
        return f"Amount {amount} debited successfully!"

    @classmethod
    def readData(cls, acc):
        user_data = [i for i in Bank.data if i["AccountNo."] == acc]
        if not user_data:
            return None
        return user_data[0]

    @classmethod
    def deleteData(cls, acc, pin):
        user_data = [i for i in Bank.data if i["AccountNo."] == acc and i["pin"] == pin]
        if not user_data:
            return "No user data present"
        index = Bank.data.index(user_data[0])
        Bank.data.pop(index)
        Bank.updatemethod()
        return "Your data deleted successfully"


# Streamlit UI
st.title("🏦 Bank Management System")

menu = ["Create Account", "Deposit Money", "Withdraw Money", "Read Data", "Delete Account"]
choice = st.sidebar.selectbox("Select Action", menu)

if choice == "Create Account":
    st.subheader("Create a New Account")
    name = st.text_input("Enter your name")
    age = st.number_input("Enter your age", min_value=0)
    number = st.number_input("Enter your number", min_value=1000000000, max_value=9999999999, step=1)
    pin = st.number_input("Enter 4 digit pin", min_value=1000, max_value=9999, step=1)
    if st.button("Create"):
        acc = Bank.createAccount(name, age, number, pin)
        if acc:
            st.success("Account Created Successfully!")
            st.json(acc)
        else:
            st.error("User cannot be created. Age must be 18+ and PIN must be 4 digits.")

elif choice == "Deposit Money":
    st.subheader("Deposit Money")
    acc = st.text_input("Enter Account Number")
    pin = st.number_input("Enter your 4 digit pin", min_value=1000, max_value=9999, step=1)
    amount = st.number_input("Enter amount to deposit", min_value=1)
    if st.button("Deposit"):
        result = Bank.depositMoney(acc, pin, amount)
        st.info(result)

elif choice == "Withdraw Money":
    st.subheader("Withdraw Money")
    acc = st.text_input("Enter Account Number")
    pin = st.number_input("Enter your 4 digit pin", min_value=1000, max_value=9999, step=1)
    amount = st.number_input("Enter amount to withdraw", min_value=1)
    if st.button("Withdraw"):
        result = Bank.withdrawMoney(acc, pin, amount)
        st.info(result)

elif choice == "Read Data":
    st.subheader("Read Account Data")
    acc = st.text_input("Enter Account Number")
    if st.button("Fetch Data"):
        data = Bank.readData(acc)
        if data:
            st.json(data)
        else:
            st.error("No user data found!")

elif choice == "Delete Account":
    st.subheader("Delete Account")
    acc = st.text_input("Enter Account Number")
    pin = st.number_input("Enter your 4 digit pin", min_value=1000, max_value=9999, step=1)
    if st.button("Delete"):
        result = Bank.deleteData(acc, pin)
        st.warning(result)