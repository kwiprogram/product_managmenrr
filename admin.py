import csv
import os
import msvcrt
class Product_Management:
    def __init__(self, DB_name):
        self.DB_name = DB_name
        if not os.path.exists(self.DB_name):
            with open(self.DB_name, 'w', newline='') as create:
                writer = csv.writer(create)
                writer.writerow(['CODE','NAME','QTY','PRICE','TOTAL'])

class Add_view_Product(Product_Management):
    def add(self, code, name, qty, price):
        self._code = code
        self._name = name
        self._qty = qty
        self._price = price
        self._total = qty * price
        with open(self.DB_name,'a', newline="") as product:
            writer = csv.writer(product)
            writer.writerow([self._code, self._name, self._qty, self._price, self._total])
        print(f"product {self._name} added.")
        
    def view(self):
        with open(self.DB_name,'r') as read:
            reader = csv.reader(read)
            next(reader)
            print(f"{'Code':<10}{'Name':<15}{'Quantity':<10}{'Price':<10}{'Total':<10}")
            for row in reader:
                if not row:
                    continue
                print(f"{row[0]:<10}{row[1]:<15}{row[2]:<10}${row[3]:<9}${row[4]:<10}")
                
class Edit_delete_Product(Add_view_Product):
    def edit(self):
        pass

    def delete(self):
        pass

pro = Add_view_Product('DB_product.csv')

while True:
    os.system('cls')
    print("===-------------- Admin Dashborad --------------===")
    print("1. Add product ")
    print("2. View product")
    print("3. Edit product")
    print("4. Delete product ")
    print("5. Exit program")

    choice = int(input("Choose one [1-5]: "))
    match choice:
        case 1:
            os.system('cls')
            n = int(input("How many product do you want to add?: "))
            for i in range(0,n):
                print("===== Product-",i+1,"=====")
                code = input('Input pruduct code: ')
                name = input('Input product name: ')
                qty  = int(input('Input Quantity    : '))
                price= float(input('Input price       : '))
                pro.add(code, name, qty, price)

        case 2:
            os.system('cls')
            pro.view()
            print('Press any key to be continue')
            msvcrt.getch()

        case 3:
            pass

        case 4:
            pass

        case 5:
            print("Exit dashboard...!")
            break

        case _:
            print("Invalids choise..!!")