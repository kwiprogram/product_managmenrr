import csv
import logging
import msvcrt
import os

class User:
    def __init__(self, name, email_phone):
        self._name = name
        self._email_phone = email_phone

    def record_user(self):
        logging.basicConfig(filename="user.log", filemode='a', format="%(asctime)s-%(message)s")
        logger = logging.getLogger()
        logger.setLevel(logging.WARNING)
        logger.warning(f"Buyer: {self._name}---Email or Phone: {self._email_phone}")

    def buy(self):
        pro_name = input("Enter product name: ")
        rows = []
        found = False

        with open('DB_product.csv', 'r', newline='') as f:
            reader = csv.reader(f)
            header = next(reader)
            rows.append(header)

            for row in reader:
                if row[1] == pro_name:
                    name = row[1]
                    stock = int(row[2])
                    price = float(row[3])

                    print("Product:", name)
                    print("Stock:", stock)

                    qty = int(input("Enter quantity: "))

                    if qty > stock:
                        print("Not enough stock!")
                        return

                    stock -= qty
                    total = qty * price
                    row[2] = str(stock)
                    row[4] = str(stock * price)

                    print("Total price:", total)
                    print("Purchase successful!")
                    self.record_user()
                    found = True

                rows.append(row)

        if not found:
            print("Product not found.")
            return

        with open('DB_product.csv', 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerows(rows)
                    
    def view(self):
        with open('DB_product.csv','r', newline='') as view:
            reader = csv.reader(view)
            for row in reader:
                print(f"{row[1]:<15} {row[2]:<10} ${row[3]:<10}")

name = input('Enter username: ') 
phone = input('Enter phone number: ')
user = User(name, phone)

while True:
    print('----- Welcome',user._name,' To Our Shop -----')
    print("1. View and buy our product")
    print("2. Exit")
    choice = input("Choose one [1-2]: ")
    match choice:
        case '1':
            os.system('cls')
            user.view()

            qa = input("Do you want to buy? [Y/N]: ")
            if qa.upper() == 'Y':
                os.system('cls')
                user.buy()
            else:
                print("Press any key back to menu..!")

            print('Press any key to be continue...')
            msvcrt.getch()

        case '2':
            os.system('cls')
            print("Exit program")
            print("Thank you _/\\_")
            exit()
            
        case _:
            os.system('cls')
            print("Invalids choice")
            print('Press any key to be continue...')
