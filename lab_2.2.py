# класс базовый: номер отеля Hotel Room
# номер комнаты, базовая цена за ночь (исключение добавить чтобы было не отрицательное), статус (занята ли комната)
# класс наследний стандарт/люкс (кэф за повышенный комфорт, например завтрак включенный)/ конференц-зал с почасовой оплатой, вместо оплаты за день (переопределение метода базового класса)
# метод check-in посчитать общую стоимость, каждая сумма считается по своей формуле

class HotelError(Exception):
    pass
class NumberError(HotelError):
    pass
class StatusError(Exception):
    pass

class HotelRoom():
    number : int 
    price : int
    status : bool
    def __init__(self,number):
        if int(number) <=0:
            raise NumberError("Отрицательный номер комнаты")
        else:
            self.number = number
            self.price = 100
            self.status = False
            self.dinner = False
            self.breakfast = False
            

    def check_in(self, time):
        full_price = self.price * time
        print(f"Общая стоимость номера {self.number}: {full_price:.2f} руб")

    def get_status(self):
        if self.status:
            print(f"{self.number} занят")
        else:
            print(f"{self.number} свободен")


    def book(self):
        if self.status:
            raise StatusError("Номер уже занят")
        else:
            self.status = True
            print(f"{self.number} забронирован")

    def osvobodit(self):
        if self.status:
            self.status = False
            print(f"{self.number} освобожден")
        else:
            raise StatusError("Номер уже свободен")

    def yslygi(self):
        if self.dinner:
            print(f"В стоимость {self.number} включен ужин")
        else:
            print(f"В стоимость {self.number} НЕ включен ужин")
        if self.breakfast:
            print(f"В стоимость {self.number} включен завтрак")
        else:
            print(f"В стоимость {self.number} НЕ включен завтрак")            


    



class Standart(HotelRoom):
    def __init__(self, number):
        super().__init__(number)
        self.dinner = True
        self.type = 'Стандартный'

    


class Lux(HotelRoom):
    dinner : bool
    breakfast : bool
    def __init__(self, number):
        super().__init__(number)
        self.dinner = True
        self.breakfast = True
        self.type = "Люкс"
        self.kof = 1.4

    def check_in(self, time):
        full_price = self.price * self.kof * time
        print(f"Общая стоимость номера {self.number}: {full_price:.2f} руб")

class Konference_zal(HotelRoom):
    def __init__(self, number):
        super().__init__(number)
        self.kof = 0.4
        self.type = "Конференц-зал"


    def check_in(self, time):
        full_price = self.price * self.kof * time
        print(f"Общая стоимость конференц-зала {self.number}: {full_price:.2f} руб")

numbers = {}
numbers_count = 1
while(True):
    print("""\n1.Добавить стандартный номер
2.Добавить номер люкс
3.Добавить конференц-зал
4.Выбрать номер
Выход: Enter """
)
    ch = input("Ваш выбор: ")
    try:
        match ch:
            case '1':
                number = input("Введите номер комнаты: ")
                numbers[numbers_count] = Standart(number)
                numbers_count += 1
                print(f"Стандартный номер {number} добавлен")

            case '2':
                number = input("Введите номер комнаты: ")
                numbers[numbers_count] = Lux(number)
                numbers_count += 1
                print(f"Номер люкс{number} добавлен")


            case '3':
                number = input("Введите номер конференц-зала: ")
                numbers[numbers_count] = Konference_zal(number)
                numbers_count += 1
                print(f"Конференц-зал номер {number} добавлен")


            case '4':
                for key, value in numbers.items():
                    print (f"{key} : {value.number} ({value.type})")
                ch_number = int(input("Ваш выбор: "))
                room = numbers[ch_number]
                while(True):
                    print("""\n1.Узнать статус
2.Рассчитать стоимость
3.Забронировать
4.Освободить
5.Узнать включенные услуги
Выход: Enter""")
                    ch = input("Ваш выбор: ")
                    match ch:
                        case '1':
                            room.get_status()

                        case '2':
                            time = int(input("Введите время: "))
                            room.check_in(time)

                        case '3':
                            room.book()

                        case '4':
                            room.osvobodit()

                        case '5':
                            room.yslygi()

                        case '':
                            print("Выход")
                            break


            case '':
                print("Выход")
                break
    except NumberError as e:
        print(f"Ошибка номера: {e}")
    except StatusError as e:
        print(f"Ошибка статуса: {e}")
    except Exception as e:
        print(f"Ошибка: {e}")







        


        