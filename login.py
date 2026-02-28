import os
import csv
import time
import msvcrt

is_false = True

while is_false:
    print('===== Choice =====')
    print("1. User")
    print("2. Admin")
    print("3. exit")
    role = int(input("Choose [1 to 3]: "))

    match role:
        case 1:
            os.system('cls')
            import user

        case 2:
            found = False
            countFalse = 1
            is_false = True
            while is_false:
                os.system('cls')
                print('--=== Admin Login ===--')
                username = input("Enter @username: ")
                password = input("Enter password: ")
                with open('admin.csv','r') as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        if row['username'] == username and row['password'] == password:
                            found = True
                            break
                        else:
                            alert = 3-countFalse
                            if alert == 0:
                                print("You are login too much...!")
                                import logging
                                logging.basicConfig(filename="file.log", filemode="a", format="%(asctime)s %(message)s")
                                logger = logging.getLogger()
                                logger.setLevel(logging.DEBUG)
                                logging.warning("FALSE LOGIN 3 TIME!")
                                found = False
                                is_false = False
                            else:
                                print(f"You have {alert} to login.")
                                print("Try again...!")
                                time.sleep(0.7)
                                os.system('cls')
                                countFalse +=1
                if found:
                    os.system('cls')
                    import admin
                    break

        case 3:
            exit()

        case _:
            os.system('cls')
            print('invalids choice!!')

            print('Press any key to be continue')
            msvcrt.getch()

