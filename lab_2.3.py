# базовый цветок: длина цвет подрезаны ли концы стоимость 
# собирать в букет 
# наследники хризантема кустовая или нет
# роза страна
# сумма букета

class FlowerError(Exception):
    pass
class LenghtError(FlowerError):
    pass
class PriceError(FlowerError):
    pass
class KonecError(FlowerError):
    pass
class TypeError(FlowerError):
    pass
class VidError(FlowerError):
    pass
class ChoiceError(FlowerError):
    pass
class ByketError(FlowerError):
    pass
class FlowersError(FlowerError):
    pass

class Flower():

    def __init__(self, type, lenght, colour, price):
        if lenght <=0:
            raise LenghtError("Длина не может быть <= 0")
        else:
            self.lenght = lenght
            self.type = type
        self.colour = colour
        self.konec = False
        if price <=0:
            raise PriceError("Цена не может быть <= 0")
        else:
            self.price = price

    def podrez_konec(self):
        if self.konec:
            raise KonecError("Конец уже подрезан")
        else:
            if self.lenght > 1:
                self.lenght -= 1
                self.konec = True
            else:
                raise KonecError("Невозможно подрезать, длина слишком коротка")
        print("Конец подрезан")

    def harakteristiki(self):
        
        print(f"Тип: {self.type}\n"
              f"Длина: {self.lenght}\n"
              f"Цвет: {self.colour}\n"
              f"Цена: {self.price}")
        if self.konec:
            print("Конец: подрезан")
        else:
            print("Конец: НЕ подрезан")
        

class Hrizantema(Flower):
    def __init__(self, lenght, colour, price, vid):
        super().__init__("хризантема", lenght, colour, price)
        self.vid = vid

    def harakteristiki(self):
        super().harakteristiki()
        print(f"Вид: {self.vid}")

class Roze(Flower):
    def __init__(self, lenght, colour, price, country):
        super().__init__("роза", lenght, colour, price)
        self.country = country   

    def harakteristiki(self):
        super().harakteristiki()
        print(f"Страна: {self.country}")

byket = {}
byket_count = 0
flowers = {}
flowers_count = 0
while(True):

    print("\n1.Добавить цветок",
          "2.Выбрать цветок",
          "3.Добавить в букет",
          "4.Посмотреть состав букета",
          "5.Цена букета",
          "Выход: Enter", sep ='\n')
    try:
        ch = input("Ваш выбор: ")
        match ch:
            case '1':
                types = ["хризантема", "роза"]
                
                print("1.хризантема\n"
                      "2.роза")
                type = int(input("Выберите вид цветка: "))
                if not type == 1 and not type == 2:
                    raise TypeError("Такого вида нет")
                lenght = int(input("Введите длину: "))
                colour = input("Введите цвет: ")
                price = int(input("Введите цену: "))

                if type == 1:
                    vids = ["одинарная", "кустовая"]
                    print("1.одинарная\n"
                          "2.кустовая")
                    vid = int(input("Введите номер вида: "))
                    if not vid == 1 and not vid == 2:
                        raise VidError("Такого вида нет")
                    flowers_count +=1
                    flowers[flowers_count] = Hrizantema(lenght, colour, price, vids[vid-1])
                    print(f"хризантема ({flowers[flowers_count].lenght} см, {flowers[flowers_count].colour}, {flowers[flowers_count].price} руб, {flowers[flowers_count].vid}) добавлена")
                elif type == 2:
                    country = input("Введите страну: ")
                    flowers_count +=1
                    flowers[flowers_count] = Roze(lenght, colour, price, country)
                    print(f"роза ({flowers[flowers_count].lenght} см, {flowers[flowers_count].colour}, {flowers[flowers_count].price} руб, {flowers[flowers_count].country}) добавлена")

            case '2':
                if flowers_count == 0:
                    raise FlowersError("Нет добавленых цветов")
                for key, value in flowers.items():
                    print(f"{key} : {value.type}({value.lenght} cм, {value.colour}, {value.price} руб, ", end='')
                    if value.type == types[0]:
                        print(f"{value.vid})")
                    elif value.type == types[1]:
                        print(f"{value.country})")
                ch = int(input("Ваш выбор: "))
                flower = flowers[ch]
                while(True):
                    print("\n1.Обрезать концы\n"
                        "2.Узнать характеристики\n"
                        "Выход: Enter")
                    ch = input("Ваш выбор: ")
                    match ch:
                        case '1':
                            flower.podrez_konec()
                        case '2':
                            flower.harakteristiki()
                        case '':
                            print("Выход")
                            break
                        case _:
                            raise ChoiceError("Такого выбора нет")
                    
            case '3':
                for key, value in flowers.items():
                    print(f"{key} : {value.type}({value.lenght} cм, {value.colour}, {value.price} руб,", end='')
                    if value.type == types[0]:
                        print(f"{value.vid})")
                    elif value.type == types[1]:
                        print(f"{value.country})")
                ch = int(input("Добавить в букет номер: "))
                if ch > flowers_count:
                    raise ChoiceError("Такого варианта нет")
                flower = flowers[ch]                    
                byket_count +=1
                byket[byket_count] = flower

            case '4':
                if byket_count == 0:
                    raise ByketError("В букете нет цветов")                
                for key, value in byket.items():
                    print(f"{key} : {value.type}({value.lenght} cм, {value.colour}, {value.price} руб,", end='')
                    if value.type == types[0]:
                        print(f"{value.vid})")
                    elif value.type == types[1]:
                        print(f"{value.country})")

            case '5':
                if byket_count == 0:
                    raise ByketError("В букете нет цветов")
                summa = 0
                for key, flower in byket.items():
                    summa += value.price
                    print(f"Общая сумма букета: {summa} руб")

            case '':
                print("Выход")
                break

            case _:
                raise ChoiceError("Нет такого выбора")
                
       
                
    except LenghtError as e:
        print(f"Ошибка длины: {e}")
    except PriceError as e:
        print(f"Ошибка цены: {e}")
    except KonecError as e:
        print(f"Ошибка подрезания конца: {e}")
    except TypeError as e:
        print(f"Ошибка типа: {e}")
    except VidError as e:
        print(f"Ошибка вида: {e}")
    except ChoiceError as e:
        print(f"Ошибка выбора: {e}")
    except ByketError as e:
        print(f"Ошибка букета: {e}")
    except FlowersError as e:
        print(f"Ошибка цветов: {e}")
    except Exception as e:
        print(f"Ошибка: {e}")