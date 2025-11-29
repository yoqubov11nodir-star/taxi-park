class User:
    def __init__(self, name, phone, seria, age):
        self.name = name
        self.phone = phone
        self.seria = seria
        self.age = age
        self.is_active = True

    def __str__(self):
        return f"{self.name}, {self.phone}, {self.seria}, {self.age}"

class Car:
    def __init__(self, model, brand, year, seria):
        self.model = model
        self.brand = brand
        self.year = year
        self.seria = seria
        self.is_active = True

    def __str__(self):
        return f"{self.model}, {self.brand}, {self.year}, {self.seria}"

class Order:
    def __init__(self, user_id, car_id, date_start, date_end):
        self.user_id = user_id
        self.car_id = car_id
        self.date_start = date_start
        self.date_end = date_end

class Park:
    def __init__(self, title):
        self.cars = []
        self.orders = []
        self.drivers = []
        self.title = title

    def add_car(self, model, brand, year, seria):
        car = Car(model, brand, year, seria)
        self.cars.append(car)
        print("Qo'shildi")

    def view_car(self):
        print("\n --- mashinalar ---")
        for i, car in enumerate(self.cars):
            print(f"{i}. {car}")

    def add_driver(self, name, phone, seria, age):
        driver = User(name, phone, seria, age)
        self.drivers.append(driver)
        print("Qo'shildi")

    def view_driver(self):
        print("\n --- Driverlar ---")
        for i, driver in enumerate(self.drivers):
            print(f"{i}. {driver}")

    def delete_car(self):
        seria = input("Mashinani seriyasini kiriting: ")
        for car in self.cars:
            if car.seria == seria:
                self.cars.remove(car)
                print("Mashina o'chirildi")
                return
        print("Seria topilmadi")

    def delete_driver(self):
        seria = input("Driver ni seriyasini kiriting: ")
        for driver in self.drivers:
            if driver.seria == seria:
                self.drivers.remove(driver)
                print("Driver o'chirildi")
                return
        print("Seria topilmadi")

    def show_active_drivers(self):
        for driver in self.drivers:
            if driver.is_active:
                print(f"Name: {driver.name}, Phone: {driver.phone}, Seria: {driver.seria}, Age: {driver.age}")

    def show_free_driver(self):
        for driver in self.drivers:
            if not driver.is_active:
                print(f"Name: {driver.name}, Phone: {driver.phone}, Seria: {driver.seria}, Age: {driver.age}")

    def show_free_cars(self):
        for car in self.cars:
            if not car.is_active:
                print(f"Model: {car.model}, Brand: {car.brand}, Year: {car.year}, Seria: {car.seria}")

def park_manager():
    company = Park("My Park")

    while True:
        print("\n===== PARK MANAGER =====")
        print("1. Mashina qo'shish")
        print("2. Mashina Ko'rish")
        print("3. Mashina o'chirish")
        print("4. Driver qo'shish")
        print("5. Driver ko'rish")
        print("6. Driver o'chirish")
        print("7. Aktiv driverlarni ko'rish")
        print("8. Bo'sh driverlarni ko'rish")
        print("9. Bo'sh mashinalarni ko'rish")
        print("0. Chiqish")

        choice = input("Tanlang: ")
        if choice == "1":
            model = input("Model: ")
            brand = input("Brand: ")
            year = int(input("Year: "))
            seria = input("Seria: ")
            company.add_car(model, brand, year, seria)

        elif choice == "2":
            company.view_car()

        elif choice == "3":
            company.delete_car()

        elif choice == "4":
            name = input("Name: ")
            phone = int(input("Phone: "))
            seria = input("Seria: ")
            age = int(input("Age: "))
            company.add_driver(name, phone, seria, age)

        elif choice == "5":
            company.view_driver()

        elif choice == "6":
            company.delete_driver()

        elif choice == "7":
            company.show_active_drivers()

        elif choice == "8":
            company.show_free_driver()

        elif choice == "9":
            company.show_free_cars()

        elif choice == "0":
            print("Dasturdan chiqildi")
            break

park_manager()