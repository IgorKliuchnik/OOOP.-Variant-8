import datetime  # Импортируем модуль для работы с датой и временем

# Класс водителя
class Driver:
    def __init__(self, name):  # Инициализация водителя с именем
        self.name = name

    def __str__(self):  # Строковое представление водителя
        return self.name

# Класс автомобиля
class Car:
    def __init__(self, model, driver):  # Инициализация машины с моделью и водителем
        self.model = model
        self.driver = driver

    def __str__(self):  # Строковое представление автомобиля
        return f"{self.model} ({self.driver})"

# Класс парковочного места
class ParkingSpot:
    def __init__(self, number):  # Инициализация места по номеру
        self.number = number
        self.car = None  # По умолчанию место свободно, машина не припаркована

    def is_free(self):  # Проверка, свободно ли место
        return self.car is None

# Класс парковки
class ParkingLot:
    def __init__(self, size):  # Инициализация парковки с заданным размером
        self.spots = [ParkingSpot(i+1) for i in range(size)]  # Создаем список парковочных мест
        self.load_data()  # Загружаем текущие данные о занятости из файла

    def load_data(self):  # Метод для загрузки данных о парковке из файла
        try:
            with open("parking_data.txt", "r") as f:  # Открываем файл для чтения
                for line in f:  # Проходим по строкам файла
                    parts = line.strip().split(',')  # Разделяем по запятой
                    num = int(parts[0])  # Номер места
                    model = parts[1]  # Модель автомобиля
                    driver_name = parts[2]  # Имя водителя
                    car = Car(model, Driver(driver_name))  # Создаем объект автомобиля
                    self.spots[num - 1].car = car  # Назначаем машину месту
        except FileNotFoundError:
            pass  # Если файла нет, ничего не делаем

    def save_data(self):  # Метод для сохранения данных о местам
        with open("parking_data.txt", "w") as f:  # Открываем файл для записи
            for spot in self.spots:  # Проходим по всем местам
                if spot.car:  # Если место занято
                    line = f"{spot.number},{spot.car.model},{spot.car.driver}\n"  # Форматируем строку
                    f.write(line)  # Записываем в файл

    def log_action(self, action_str):  # Метод логирования действий
        with open("parking_log.txt", "a", encoding="utf-8") as f:  # Открываем файл с кодировкой utf-8
            time_str = datetime.datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S")  # Получаем время в формате ГГГГ-ММ-ДД ЧЧ:ММ:СС
            f.write(f"{time_str} - {action_str}\n")  # Записываем лог в файл

    def park_car(self, car):  # Метод для парковки автомобиля
        for spot in self.spots:  # Ищем свободное место
            if spot.is_free():
                spot.car = car  # Назначаем машину месту
                self.save_data()  # Сохраняем состояние
                self.log_action(f"Въезд: {car} на место {spot.number}")  # Логируем
                print(f"Автомобиль припаркован на место {spot.number}")  # Сообщение пользователю
                return
        raise Exception("Нет свободных мест!")  # Если все заняты, выбрасываем ошибку

    def unpark_car(self, spot_number):  # Метод для выезда автомобиля
        if spot_number < 1 or spot_number > len(self.spots):  # Проверка корректности номера
            raise Exception("Некорректный номер места!")  # Ошибка, если неправильный номер
        spot = self.spots[spot_number - 1]  # Получаем конкретное место
        if spot.car:  # Если место занято
            car = spot.car  # Запоминаем машину
            spot.car = None  # Освобождаем место
            self.save_data()  # Сохраняем состояние
            self.log_action(f"Выезд: {car} с места {spot.number}")  # Логируем
            print(f"Автомобиль с места {spot.number} выехал")  # Сообщение
        else:
            raise Exception("Это место уже свободно!")  # Ошибка, если место свободно

    def print_status(self):  # Метод для отображения статуса
        print("Статус парковки:")  # Заголовок
        for spot in self.spots:
            if spot.car:
                print(f"Место {spot.number}: {spot.car}")  # Если занято
            else:
                print(f"Место {spot.number}: свободно")  # Если свободно


# Основная часть программы
def main():
    parking = ParkingLot(3)  # Создаём парковку на 3 места

    while True:
        print("\nВыберите действие:")  # Меню
        print("1 - Въезд автомобиля")
        print("2 - Выезд автомобиля")
        print("3 - Статус парковки")
        print("0 - Выход")
        choice = input("Введите номер действия: ")  # Ввод пользователя

        if choice == '1':  # Въезд
            model = input("Введите модель автомобиля: ")  # Модель
            driver_name = input("Введите имя водителя: ")  # Имя водителя
            car = Car(model, Driver(driver_name))  # Создаем объект автомобиля
            try:
                parking.park_car(car)  # Пытаемся припарковать
            except Exception as e:
                print("Ошибка:", e)  # Обработка ошибок

        elif choice == '2':  # Выезд
            try:
                spot_number = int(input("Введите номер места для выезда: "))  # Ввод номера места
                parking.unpark_car(spot_number)  # Выполняем выезд
            except Exception as e:
                print("Ошибка:", e)  # Обработка ошибок

        elif choice == '3':  # Статус
            parking.print_status()  # Показать текущий статус

        elif choice == '0':  # Выход
            print("Завершение программы.")
            break

        else:
            print("Некорректный выбор. Попробуйте снова.")  # Некорректный ввод

if __name__ == "__main__":  # Стандартная проверка запуска
    main()  # Вызов основной функции