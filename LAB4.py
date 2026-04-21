import random

# ------------------ КЛАССЫ ------------------
class Patient:
    """Класс ПАЦИЕНТ"""
    def __init__(self, first_name, last_name, middle_name, policy_number):
        self.first_name = first_name
        self.last_name = last_name
        self.middle_name = middle_name
        self.policy_number = policy_number

    def get_full_name(self):
        return f"{self.last_name} {self.first_name} {self.middle_name}"


class Doctor:
    """Класс ВРАЧ"""
    def __init__(self, full_name, specialty):
        self.full_name = full_name
        self.specialty = specialty
        self.free_dates = []          # массив свободных дат
        self._fill_free_dates()

    def _fill_free_dates(self):
        """Заполняет массив свободных дат случайными датами (не более 10, месяц и год фиксированы - май 2026)"""
        count = random.randint(1, 10)   # случайное количество дат от 1 до 10
        for _ in range(count):
            day = random.randint(1, 31)  # случайное число от 1 до 31 (в мае 31 день)
            date = f"{day:02d}.05.2026"
            self.free_dates.append(date)

    def has_free_date(self, date):
        """Проверяет наличие даты в расписании"""
        return date in self.free_dates

    def remove_free_date(self, date):
        """Удаляет дату из свободных (при успешной записи)"""
        if date in self.free_dates:
            self.free_dates.remove(date)
            return True
        return False

    def add_free_date(self, date):
        """Добавляет дату в свободные"""
        if date not in self.free_dates and len(self.free_dates) < 10:
            self.free_dates.append(date)
            return True
        return False

    def get_free_dates(self):
        """Возвращает список свободных дат"""
        return self.free_dates.copy()

    def __str__(self):
        return f"{self.full_name} | Специальность: {self.specialty}"


class Appointment:
    """Класс ЗАПИСЬ"""
    def __init__(self, patient_full_name, policy_number, doctor_full_name, doctor_specialty, appointment_date):
        self.patient_full_name = patient_full_name
        self.policy_number = policy_number
        self.doctor_full_name = doctor_full_name
        self.doctor_specialty = doctor_specialty
        self.appointment_date = appointment_date

    @staticmethod
    def check_availability(patient, doctor, visit_date):
        """Метод, который на вход принимает Patient, Doctor и дату и возвращает True/False при совпадении по дате"""
        return doctor.has_free_date(visit_date)

    def __str__(self):
        return (f"ЗАПИСЬ: {self.patient_full_name} | Полис: {self.policy_number} | "
                f"Врач: {self.doctor_full_name} ({self.doctor_specialty}) | Дата: {self.appointment_date}")


# ------------------ ГЛОБАЛЬНЫЕ ДАННЫЕ ------------------
doctors_list = []          # список всех врачей
current_patient = None     # текущий пациент
current_appointments = []  # список записей


# ------------------ ИНИЦИАЛИЗАЦИЯ ВРАЧЕЙ ------------------
def init_doctors():
    """Создает массив объектов класса ВРАЧ (5 штук) через пользовательский конструктор"""
    global doctors_list
    doctors_list = [
        Doctor("Иванов Иван Иванович", "Терапевт"),
        Doctor("Петрова Мария Сергеевна", "Офтальмолог"),
        Doctor("Сидоров Алексей Владимирович", "Хирург"),
        Doctor("Кузнецова Елена Павловна", "Кардиолог"),
        Doctor("Морозов Дмитрий Андреевич", "Невролог")
    ]
    print("База врачей инициализирована (5 специалистов).")
    print("У каждого врача случайным образом сгенерированы свободные даты (от 1 до 10 дат в мае 2026).")


# ------------------ ФУНКЦИЯ 1: ПОСМОТРЕТЬ ВСЕХ ВРАЧЕЙ ------------------
def show_all_doctors():
    """Выводит список всех врачей с их специальностями"""
    print("\n=== СПИСОК ВСЕХ ВРАЧЕЙ ===")
    if not doctors_list:
        print("Список врачей пуст.")
        return
    
    for idx, doctor in enumerate(doctors_list, 1):
        print(f"{idx}. {doctor}")
    print(f"Всего врачей: {len(doctors_list)}")


# ------------------ ФУНКЦИЯ 2: ПОСМОТРЕТЬ СВОБОДНЫЕ ДАТЫ КОНКРЕТНОГО ВРАЧА ------------------
def show_doctor_free_dates():
    """Показывает свободные даты для выбранного врача"""
    if not doctors_list:
        print("Список врачей пуст.")
        return
    
    print("\n=== ПРОСМОТР СВОБОДНЫХ ДАТ ВРАЧА ===")
    for idx, doctor in enumerate(doctors_list, 1):
        print(f"{idx}. {doctor.full_name} ({doctor.specialty})")
    
    try:
        choice = int(input("\nВыберите номер врача: ")) - 1
        if 0 <= choice < len(doctors_list):
            doctor = doctors_list[choice]
            free_dates = doctor.get_free_dates()
            print(f"\nВрач: {doctor.full_name}")
            print(f"Специальность: {doctor.specialty}")
            if free_dates:
                print("Свободные даты (май 2026):")
                for date in sorted(free_dates):
                    print(f"  - {date}")
                print(f"Всего свободных дат: {len(free_dates)}")
            else:
                print("Нет свободных дат.")
        else:
            print("Неверный номер врача.")
    except ValueError:
        print("Ошибка: введите число.")


# ------------------ ФУНКЦИЯ 3: ВВОД ДАННЫХ ПАЦИЕНТА ------------------
def input_patient_data():
    """Ввод данных о пациенте с консоли (без даты)"""
    global current_patient
    print("\n=== Ввод данных пациента ===")
    first_name = input("Имя: ").strip()
    last_name = input("Фамилия: ").strip()
    middle_name = input("Отчество: ").strip()
    policy = input("Номер полиса: ").strip()

    current_patient = Patient(first_name, last_name, middle_name, policy)
    print("Данные пациента сохранены.")


# ------------------ ФУНКЦИЯ 4: ЗАПИСАТЬСЯ К КОНКРЕТНОМУ ВРАЧУ ------------------
def make_appointment_to_doctor():
    """Запись к выбранному врачу (с указанием даты в момент записи)"""
    global current_appointments, current_patient
    
    if current_patient is None:
        print("Ошибка: сначала введите данные пациента (пункт 3).")
        return
    
    if not doctors_list:
        print("Список врачей пуст.")
        return
    
    print("\n=== ЗАПИСЬ К ВРАЧУ ===")
    print(f"Пациент: {current_patient.get_full_name()}")
    print(f"Номер полиса: {current_patient.policy_number}")
    
    # Ввод даты в момент записи
    print("\nДоступные даты: май 2026 (01.05.2026 - 31.05.2026)")
    visit_date = input("Введите желаемую дату посещения (дд.мм.гггг, например 15.05.2026): ").strip()
    
    print("\nВыберите врача:")
    for idx, doctor in enumerate(doctors_list, 1):
        print(f"{idx}. {doctor.full_name} ({doctor.specialty})")
    
    try:
        choice = int(input("\nВведите номер врача: ")) - 1
        if 0 <= choice < len(doctors_list):
            doctor = doctors_list[choice]
            
            # Проверяем доступность даты через метод класса ЗАПИСЬ
            if Appointment.check_availability(current_patient, doctor, visit_date):
                # Создаем запись
                appointment = Appointment(
                    current_patient.get_full_name(),
                    current_patient.policy_number,
                    doctor.full_name,
                    doctor.specialty,
                    visit_date
                )
                current_appointments.append(appointment)
                print(f"\n[УСПЕШНО] Запись создана!")
                print(appointment)
            else:
                print(f"\n[ОТКАЗ] Нет свободной даты {visit_date} у врача {doctor.full_name} ({doctor.specialty})")
                print(f"Свободные даты врача: {doctor.get_free_dates()}")
        else:
            print("Неверный номер врача.")
    except ValueError:
        print("Ошибка: введите число.")


# ------------------ ФУНКЦИЯ 5: ПОКАЗАТЬ ВСЕ ЗАПИСИ ------------------
def show_all_appointments():
    """Выводит все существующие записи"""
    print("\n=== ВСЕ ЗАПИСИ ===")
    if not current_appointments:
        print("Нет ни одной записи.")
        return
    
    for idx, appointment in enumerate(current_appointments, 1):
        print(f"{idx}. {appointment}")
    print(f"Всего записей: {len(current_appointments)}")


# ------------------ ФУНКЦИЯ 6: ИЗМЕНЕНИЕ ПОЛЕЙ ОБЪЕКТОВ ------------------
def modify_data():
    """Изменяет значения полей объектов в соответствии с результатом выполнения программы"""
    global current_patient, doctors_list, current_appointments
    print("\n=== Изменение данных (результат выполнения программы) ===")

    changes_made = False

    # Если есть успешные записи, удаляем использованные даты из свободных у врачей
    if current_appointments:
        for app in current_appointments:
            if app is not None:
                for doctor in doctors_list:
                    if doctor.full_name == app.doctor_full_name:
                        if doctor.remove_free_date(app.appointment_date):
                            print(f"  Врач {doctor.full_name}: дата {app.appointment_date} занята (удалена из свободных).")
                            changes_made = True

    if not changes_made:
        print("  Изменения не требуются (нет записей или даты уже были заняты).")
    else:
        print("Изменения полей объектов выполнены.")


# ------------------ ФУНКЦИЯ ПРОСМОТРА ВСЕХ ДАННЫХ (ДЛЯ КОНТРОЛЯ) ------------------
def show_all_data():
    """Отображает текущее состояние всех объектов"""
    print("\n=== ТЕКУЩЕЕ СОСТОЯНИЕ ===")
    print("--- Врачи ---")
    for d in doctors_list:
        print(f"  {d.full_name} ({d.specialty})")
        print(f"    Свободные даты (май 2026): {sorted(d.free_dates) if d.free_dates else 'Нет дат'}")
    print("--- Пациент ---")
    if current_patient:
        print(f"  {current_patient.get_full_name()}, Полис: {current_patient.policy_number}")
    else:
        print("  Не задан")
    print("--- Записи ---")
    if current_appointments:
        for a in current_appointments:
            print(f"  {a}")
    else:
        print("  Нет записей")


# ------------------ ФУНКЦИЯ СБРОСА ДАННЫХ ------------------
def reset_data():
    """Сбрасывает все данные (очищает записи и заново генерирует расписание врачей)"""
    global current_patient, current_appointments, doctors_list
    print("\n=== СБРОС ДАННЫХ ===")
    current_patient = None
    current_appointments = []
    # Пересоздаем врачей с новой случайной генерацией дат
    init_doctors()
    print("Все данные сброшены.")


# ------------------ ГЛАВНОЕ МЕНЮ ------------------
def show_menu():
    print("\n" + "=" * 55)
    print("СЕРВИС ЗАПИСИ К ВРАЧУ")
    print("1. Посмотреть всех врачей")
    print("2. Посмотреть свободные даты врача")
    print("3. Ввести данные пациента")
    print("4. Записаться к врачу")
    print("5. Посмотреть все записи")
    print("6. Изменить поля объектов (результат выполнения)")
    print("7. Показать все данные (отладка)")
    print("8. Сбросить все данные")
    print("0. Выход")
    print("=" * 55)


# ------------------ MAIN ------------------
def main():
    init_doctors()   # создаем массив из 5 врачей со случайными датами

    while True:
        show_menu()
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            show_all_doctors()
        elif choice == "2":
            show_doctor_free_dates()
        elif choice == "3":
            input_patient_data()
        elif choice == "4":
            make_appointment_to_doctor()
        elif choice == "5":
            show_all_appointments()
        elif choice == "6":
            modify_data()
        elif choice == "7":
            show_all_data()
        elif choice == "8":
            reset_data()
        elif choice == "0":
            print("Выход из программы.")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")


if __name__ == "__main__":
    main()