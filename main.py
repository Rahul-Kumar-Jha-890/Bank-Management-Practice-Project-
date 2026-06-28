#THIS FILE IS THE ORIGINAL(done by me) VERSION.

import json
import random
import string
from pathlib import Path

class Bank:

    #Creating dummy data for the original data.json
    database = 'data.json'   #Copy the path of data.json
    data = []               
    try:
        if Path(database).exists:   
            with open(database,"r") as fs:
                data = json.loads(fs.read())
        
        else:
            print("No such file exists.")
    
    except Exception as err:
        print("Exception ocurred : {err}")


#HELPER FUNCTIONS

    @staticmethod  
    def __update():     #Updates the dummy data into original data.json
        with open(Bank.database,"w") as fs:
            fs.write(json.dumps(Bank.data))

    @staticmethod
    def __accNoGenerate():
        alpha = random.choices(string.ascii_letters,k=3)
        num = random.choices(string.digits,k=2)
        spchar = random.choices("!@#$%^&*()",k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)

    #CREATE ACCOUNT SECTION

    def createAccount(self):
        info = {     #data.json stored data in key:value pairs
            "name" : input("Enter name :"),
            "age" : int(input("Enter age : ")),
            "email" : input("Enter email :"),
            "pin" : int(input("Enter 4 digit pin: ")),
            "accountNo" : Bank.__accNoGenerate(),
            "balance" : 0
        }
        if info['age']<18 or len(str(info['pin'])) !=4:
            print("Not eligible for account opening.")
        else:
            print("Account created.")
            for i in info:
                print(f"{i} : {info[i]}")
            print("Note down your account number.")

            Bank.data.append(info)  #Copy account data into our infile dummy data.
            Bank.__update()  #update the created account data in data.json file.

#DEPOSIT MONEY SECTION

    def depositMoney(self):
        acc = input("Enter account no. = ")
        pin = int(input("Enter pin = "))

        userdata = [i for i in Bank.data if i["accountNo"] == acc and i["pin"] == pin]
        if userdata == False:
            print("No data found")
        else:
            amount = int(input("Enter money to be deposited = "))
            if amount>10000 and amount<0:
                print("Not allowed")
            else:
                #print(userdata)  error as it prints entire dictionary. we have to update only the key.
                userdata[0]["balance"] += amount   #Updates the amount in dummy data which is accessed by userdata.
                Bank.__update()
                print("Amount deposited successfully.")

#WITHDRAW MONEY SECTION

    def withdrawMoney(self):
        acc = input("Enter account no. = ")
        pin = int(input("Enter pin = "))

        userdata = [i for i in Bank.data if i["accountNo"] == acc and i["pin"] == pin]
        if userdata == False:
            print("No data found")
        else:
            amount = int(input("Enter money to be withdrawn = "))
            if userdata[0]["balance"] < amount:
                print("Insufficient Balance.")

            else:
                userdata[0]["balance"] -= amount   #Updates the amount in dummy data which is accessed by userdata.
                Bank.__update()
                print("Amount deposited successfully.")

#SHOW DETAILS METHOD

    def showDetails(self):
        acc = input("Enter account no. = ")
        pin = int(input("Enter pin = "))

        userdata = [i for i in Bank.data if i["accountNo"] == acc and i["pin"] == pin]

        print("Account info : \n")
        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")

#UPDATE DETAILS METHOD

    def updateDetails(self):
        acc = input("Enter account no. = ")
        pin = int(input("Enter pin = "))

        userdata = [i for i in Bank.data if i["accountNo"] == acc and i["pin"] == pin]

        if userdata == False:
            print("No such data found")

        else:
            print("You cannot change age, accNo and DOB")
            
            print("Fill the details to change or leave it empty for no change.")

            newData = {
                "name" : input("Enter new name or press enter to skip : "),
                "email" : input("Enter new email or press enter to skip : "),
                "pin" : input("Enter new pin or press enter to skip : ")
            } 
            if newData["name"] == "":  #Empty string means user has not updated. 
                newData["name"] == userdata[0]["name"]
            if newData["email"] == "":
                newData["email"] == userdata[0]["email"]
            if newData["pin"] == "":
                newData["pin"] == userdata[0]["pin"]
            
            newData["age"] = userdata[0]["age"]
            newData["accountNo"] = userdata[0]["accountNo"]
            newData["balance"] = userdata[0]["balance"]

            if type(newData["pin"]) == str:
                newData["pin"] = int(newData["pin"]) 
            
            for i in newData:
                if newData[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i] = newData[i]
            
            Bank.__update()
            print("Details updated successfully.5")

#DELETE ACCOUNT SECTION

    def deleteAcc(self):
        acc = input("Enter account no. = ")
        pin = int(input("Enter pin = "))

        userdata = [i for i in Bank.data if i["accountNo"] == acc and i["pin"] == pin]

        if userdata == False:
            print("No such data found")
        else:
            check = input("Press Y if you really want to delete account. Else N")
            if check =="N" or check =="n":
                print("Pass")
            else:
                index = Bank.data.index[userdata[0]]
                Bank.index.pop(index)
                print("Account deleted successfully.")

                Bank.__update()

user = Bank()
print("Press 1 for creating an account")
print("Press 2 to deposit money")
print("Press 3 to withdraw money.")
print("Press 4 for account details.")
print("Press 5 to update details.")
print("Press 6 to delete account.")

check = int(input("Enter your response = "))
if check == 1:
    user.createAccount()

if check==2:
    user.depositMoney()

if check == 3:
    user.withdrawMoney()

if check ==4:
    user.showDetails()

if check == 5:
    user.updateDetails()

if check == 6:
    user.deleteAcc()