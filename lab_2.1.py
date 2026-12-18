# система умного дома
# реализовать классы базовый класс умные девайсы
# название девайса и атрбут вкл,выкл методы для вкл выкл и узнать состояние
# классы наследники деваайсы: свет бытоввая техника и тд.
# уровень яркости. температуру менять водоснабжения на эконоимию воды
# класс контроля добавить сутройства на проверку всез девайсов
class HomeError(Exception):
    pass
class StatusError(HomeError):
    pass
class TemperatureError(HomeError):
    pass
class SilaError(HomeError):
    pass
class ColourError(HomeError):
    pass
class NoDevicesError(HomeError):
    pass
class NoChoiceError(HomeError):
    pass

class Devices():
    name : str
    status: bool

    def __init__(self, name):
        self.name = name
        self.status = False

    def on(self):
        if self.status == False:
            self.status = True
            print(f"{self.name} включен")
        else:
            raise StatusError(f"Невозможно включить, так как {self.name} уже включен")
    def off(self):
        if self.status == True:
            self.status = False
            print(f"{self.name} выключен")
        else:
            raise StatusError(f"Невозможно выключить, так как {self.name} уже выключен")

    def get_status(self):
        if self.status == True:
            print(f"{self.name} включен")
        else:
            print(f"{self.name} выключен")

class Chaynik(Devices):
    temp : int
    def __init__(self, name):
        super().__init__(name)
        self.temp = 20

    def get_temp(self):
        print(f"Температура {self.name} {self.temp} градусов")

    def vskipyatit(self):
        self.status = True
        self.temp = 100
        print(f"{self.name} вскипятил воду\nТемпература {self.name} {self.temp} градусов")
        self.status = False

    def nagret(self, temp):
        if 20 < temp < 100:
            self.status = True
            self.temp = temp
            print(f"{self.name} нагрел воду\nТемпература {self.name} {self.temp} градусов")
            self.status = False
        else:
            raise TemperatureError(f"{self.name} не поддерживает температуру {self.temp} градусов")

class Kondicioner(Devices):
    temp : int
    sila : int

    def __init__(self, name):
        super().__init__(name)
        self.temp = 20
        self.sila = 3

    def temperatura(self, temp):
        if 10 <= temp <= 30:
            self.temp = temp
            print(f"Для {self.name} установлена температура {self.temp} градусов")
        else:
            raise TemperatureError(f"{self.name} не поддерживает температуру {self.temp} градусов")

    def set_sila(self, sila):
        if 1 <= sila <= 5:
            self.sila = sila
            print(f"Для {self.name} установлена мощность {self.sila}")
        else:
            raise SilaError(f"{self.name} не поддерживает мощность {self.sila}")

class Svet(Devices):
    sila : int
    colour : str
    colours : list

    def __init__(self, name):
        super().__init__(name)
        self.sila = 3
        self.colour = "белый"
        self.colours = ["белый", "розовый", "красный", "заленый", "синий", "желтый", "фиолетовый"]


    def color(self, colour):
            if colour in self.colours:
                self.colour = colour
                print(f"Для {self.name} установлен {self.colour} цвет")
            else:
                raise ColourError(f"{self.name} не поддерживает {self.colour} цвет")
            
    def set_sila(self, sila):
        if 1 <= sila <= 5:
            self.sila = sila
            print(f"Для {self.name} установлена мощность {self.sila}")
        else:
            raise SilaError(f"{self.name} не поддерживает мощность {self.sila}")

devices = {}
devices_count = 0
while(True):
    print("""1.Добавить чайник
2.Добавить кондиционер
3.Добавить свет
4.Добавить устройство(с функциями вкл/ выкл)
5.Выбрать устройство
Выход - Enter""")
    try:
        ch = input("Ваш выбор: ")
        match ch:
            case '1':
                name = input("Введите название чайника: ")
                devices_count += 1
                devices[devices_count] = Chaynik(name)

            case "2":
                name = input("Введите название кондиционера: ")
                devices_count += 1
                devices[devices_count] = Kondicioner(name)         

            case '3':
                name = input("Введите название света: ")
                devices_count += 1
                devices[devices_count] = Svet(name)           

            case '4':
                name = input("Введите название девайса: ")
                devices_count += 1
                devices[devices_count] = Devices(name)

            case '5':
                if devices_count == 0:
                    raise NoDevicesError("Девайсов нет")
                else:
                    for key, falue in devices.items():
                        print(f"{key} : {falue.name}")
                    number_device = int(input("Введите новер девайса: "))
                    print(f"Вы выбрали {devices[number_device].name}")
                    device = devices[number_device]

                    if type(device) == Devices:
                        while(True):
                            print(f"""1.Включить {device.name}
2.Выключить {device.name}
3.Статус {device.name}
Выход - Enter""")
                            ch = input("Ваш выбор: ")
                            match ch:
                                case '1':
                                    device.on()
                                case '2':
                                    device.off()
                                case '3':
                                    device.get_status()
                                case '':
                                    print("ВЫХОД")
                                    break
                                case _:
                                    raise NoChoiceError("Нет такого выбора")
                            
                    elif type(device) == Chaynik:
                        while(True):     
                            print(f"""1.Включить {device.name}
2.Выключить {device.name}
3.Статус {device.name}
4.Узнать температуру {device.name}
5.Вскипятить {device.name}
6.Нагреть {device.name} до температуры 
Выход - Enter""")
                            ch = input("Ваш выбор: ")
                            match ch:
                                case '1':
                                    device.on()
                                case '2':
                                    device.off()
                                case '3':
                                    device.get_status()
                                case '4':
                                    device.get_temp()
                                case '5':
                                    device.vskipyatit()
                                case '6':
                                    temp = int(input("Введите температуру до которой надо нагреть(20-100): "))
                                    device.nagret(temp)    
                                case '':
                                    print("ВЫХОД")
                                    break
                                case _:
                                    raise NoChoiceError("Нет такого выбора")
                                
                    elif type(device) == Kondicioner:
                        while(True):
                            print(f"""1.Включить {device.name}
2.Выключить {device.name}
3.Статус {device.name}
4.Установить температуру {device.name}
5.Установить мощность {device.name}
Выход - Enter""")
                            ch = input("Ваш выбор: ")
                            match ch:
                                case '1':
                                    device.on()
                                case '2':
                                    device.off()
                                case '3':
                                    device.get_status()
                                case '4':
                                    temp = int(input("Введите температуру(10-30): "))
                                    device.temperatura(temp)
                                case '5':
                                    sila = int(input("Введите мощность(1-5): "))
                                    device.set_sila(sila)
                                case '':
                                    print("ВЫХОД")
                                    break
                                case _:
                                    raise NoChoiceError("Нет такого выбора")
                                
                    elif type(device) == Svet:
                            while(True):
                                print(f"""1.Включить {device.name}
2.Выключить {device.name}
3.Статус {device.name}
4.Установить цвет {device.name}
5.Установить мощность {device.name}
Выход - Enter""")
                                ch = input("Ваш выбор: ")
                                match ch:
                                    case '1':
                                        device.on()
                                    case '2':
                                        device.off()
                                    case '3':
                                        device.get_status()
                                    case '4':
                                        print(device.colours)
                                        colour = input("Введите цвет: ")
                                        device.color(colour)
                                    case '5':
                                        sila = int(input("Введите мощность(1-5): "))
                                        device.set_sila(sila)
                                    case '':
                                        print("ВЫХОД")
                                        break
                                    case _:
                                        raise NoChoiceError("Нет такого выбора")

            case '':
                print("ВЫХОД")
                break
            case _:
                raise NoChoiceError("Нет такого выбора")
    except StatusError as e:
        print(f"Ошибка статуса: {e}")
    except TemperatureError as e:
        print(f"Ошибка температуры: {e}")       
    except SilaError as e:
        print(f"Ошибка мощности: {e}")
    except ColourError as e:
        print(f"Ошибка цвета: {e}")
    except NoChoiceError as e:
        print(f"Ошибка выбора: {e}")
    except NoDevicesError as e:
        print(f"Ошибка девайсов: {e}")
    except Exception as e:
        print(f"Ошибка: {e}")            

    
        








