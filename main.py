# Списки с данными
flights = []
passengers = []
bookings = []

# добавление рейса
def add_flight():
    number = input("Введите номер рейса: ")
    origin = input("Откуда: ")
    destination = input("Куда: ")
    date = input("Дата (дд.мм.гггг): ")
    time = input("Время (чч:мм): ")
    seats = int(input("Количество мест: "))
    price = float(input("Цена билета: "))
    
    flight = {
        'number': number,
        'origin': origin,
        'destination': destination,
        'date': date,
        'time': time,
        'seats': seats,
        'price': price,
        'booked': 0
    }
    flights.append(flight)
    print(f"Рейс {number} добавлен.")

def show_flights():
    print("\n--- Список рейсов ---")
    for flight in flights:
        available = flight['seats'] - flight['booked']
        print(f"{flight['number']}: {flight['origin']} -> {flight['destination']} ({flight['date']} {flight['time']})")
        print(f"   Свободно мест: {available}/{flight['seats']}, Цена: {flight['price']} руб.")

# функции пасажиров
def add_passenger():
    first_name = input("Имя: ")
    last_name = input("Фамилия: ")
    passport = input("Номер паспорта: ")
    
    passenger = {
        'first_name': first_name,
        'last_name': last_name,
        'passport': passport
    }
    passengers.append(passenger)
    print(f"Пассажир {first_name} {last_name} добавлен.")

def show_passengers():
    print("\n--- Список пассажиров ---")
    for passenger in passengers:
        print(f"{passenger['last_name']} {passenger['first_name']}, Паспорт: {passenger['passport']}")

# бронироание
def book_ticket():
    flight_number = input("Введите номер рейса: ")
    passport_number = input("Введите номер паспорта пассажира: ")
    
    flight = None
    for f in flights:
        if f['number'] == flight_number:
            flight = f
            break
    
    if not flight:
        print("Рейс не найден.")
        return
    
    passenger = None
    for p in passengers:
        if p['passport'] == passport_number:
            passenger = p
            break
    
    if not passenger:
        print("Пассажир не найден.")
        return
    
    # доступность мест
    available = flight['seats'] - flight['booked']
    if available <= 0:
        print("Нет свободных мест на этот рейс.")
        return
    
    # бронь
    booking = {
        'flight_number': flight_number,
        'passport': passport_number,
        'status': 'confirmed'
    }
    bookings.append(booking)
    
    flight['booked'] += 1
    
    print(f"Бронь создана! Пассажир: {passenger['last_name']} {passenger['first_name']}")
    print(f"Рейс: {flight['origin']} -> {flight['destination']} ({flight['date']})")
    print(f"Цена: {flight['price']} руб.")

def show_bookings():
    print("\n--- Список броней ---")
    for booking in bookings:
        # инфа о рейсе
        flight_info = "Not found"
        for f in flights:
            if f['number'] == booking['flight_number']:
                flight_info = f"{f['origin']} -> {f['destination']} ({f['date']})"
                break
        
        # инфа о пасажире
        passenger_info = "Not found"
        for p in passengers:
            if p['passport'] == booking['passport']:
                passenger_info = f"{p['last_name']} {p['first_name']}"
                break
        
        print(f"Flight: {booking['flight_number']} ({flight_info})")
        print(f"Passenger: {passenger_info}, Status: {booking['status']}")
        print("-" * 30)

# меню
def main_menu():
    while True:
        print("\n=== СИСТЕМА БРОНИРОВАНИЯ БИЛЕТОВ ===")
        print("1. Добавить рейс")
        print("2. Показать все рейсы")
        print("3. Добавить пассажира")
        print("4. Показать всех пассажиров")
        print("5. Забронировать билет")
        print("6. Показать все брони")
        print("0. Выход")
        
        choice = input("Выберите действие: ")
        
        if choice == "1":
            add_flight()
        elif choice == "2":
            show_flights()
        elif choice == "3":
            add_passenger()
        elif choice == "4":
            show_passengers()
        elif choice == "5":
            book_ticket()
        elif choice == "6":
            show_bookings()
        elif choice == "0":
            print("До свидания.")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")


flights.append({
    'number': 'SU-100',
    'origin': 'Moscow',
    'destination': 'Saint Petersburg',
    'date': '15.12.2023',
    'time': '10:00',
    'seats': 150,
    'price': 3500.0,
    'booked': 0
})
    
flights.append({
    'number': 'SU-200',
    'origin': 'Moscow',
    'destination': 'Sochi',
    'date': '16.12.2023',
    'time': '14:30',
    'seats': 120,
    'price': 4500.0,
    'booked': 0
})
    
flights.append({
    'number': 'SU-300',
    'origin': 'Moscow',
    'destination': 'New York',
    'date': '17.12.2023',
    'time': '08:15',
    'seats': 200,
    'price': 25000.0,
    'booked': 0
})
    
passengers.append({
    'first_name': 'Ivan',
    'last_name': 'Ivanov',
    'passport': '1234567890'
})
    
passengers.append({
    'first_name': 'Petr',
    'last_name': 'Petrov',
    'passport': '0987654321'
})
    
passengers.append({
    'first_name': 'Maria',
    'last_name': 'Sidorova',
    'passport': '1122334455'
})

main_menu()
