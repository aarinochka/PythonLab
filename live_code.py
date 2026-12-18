# базовый класс: игровой предмет вес прочность название 
# прочность 0-100
# прочность 0 - предмет ломается и его нельзя использовать 
# наследники: оружие броня аптечка 
# оружие : показатель урона при использовании - прочность
# броня показатель защиты при получении удара поглащает часть урона и теряет прочность 
# аптечка все восстанавливает 
# персонаж в бою активирует оружие и наносит урон кому-то 
# броня надевается 

class Game_predmetError(Exception):
     pass
class ProchnostError(Game_predmetError):
     pass
class VesError(Game_predmetError):
     pass
class ChoiceError(Game_predmetError):
     pass
class Personazh():
    def __init__(self, name,  oryzhie, bronya, aptechka):
          self.name = name
          self.oryzhie = oryzhie
          self.bronya = bronya
          self.aptechka = aptechka
    def use_aptechka(self):
            if self.aptechka.prochnost <=0:
                raise ProchnostError("Этот предмет уже нельзя использовать")
            else:
                self.aptechka.prochnost -=10
                self.oryzhie.prochnost = 100
                self.bronya.prochnost = 100
                print("Аптечка использована")

    def vse_harakteristiki(self):
         oryzhie.harakteristiki()
         bronya.harakteristiki()
         aptechka.harakteristiki()
         

          
class Game_predmet():
    def __init__ (self, name, ves, prochnost):
            self.name = name
            if ves <=0:
                 raise VesError("Вес должен быть положительным")
            else:
                self.ves = ves
            if prochnost > 100 or prochnost < 0:
                raise ProchnostError("Прочность должна быть 0-100")
            else:
                 self.prochnost = prochnost
    def use(self):
         if self.prochnost == 0:
            raise ProchnostError("Этот предмет уже нельзя использовать")
         else:
            self.prochnost -=10
            if self.prochnost < 0:
                 self.prochnost = 0

    def harakteristiki(self):
         print(f"{self.name}: ")
         print(f"Вес: {self.ves}")
         print(f"Прочность: {self.prochnost}")
   



class Oryzhie(Game_predmet):
    def __init__(self, name, ves, prochnost, pokaz_yron):
        super().__init__(name, ves, prochnost)
        self.pokaz_yron = pokaz_yron

    def use(self):
        super().use()
        print(f"Нанесено {self.pokaz_yron} урона")

    def harakteristiki(self):
        super().harakteristiki()
        print(f"Показатель урона: {self.pokaz_yron}")


class Bronya(Game_predmet):
    def __init__(self, name, ves, prochnost, pokaz_zahita):
        super().__init__(name, ves, prochnost)
        self.pokaz_zahita = pokaz_zahita
    def use(self, yron):
        if self.pokaz_zahita >= yron:
             print("Урон не нанесен")
        else:
             print(f"Получено {yron-self.pokaz_zahita} урона")
    def harakteristiki(self):
        super().harakteristiki()
        print(f"Показатель защиты: {self.pokaz_zahita}")


class Aptechka(Game_predmet):
    def __init__(self, name, ves, prochnost):
        super().__init__(name, ves, prochnost)


personazh = {}
count_personazh = 0
while(True):
    try:
          print("""
1.Добавить персонажа
2.Выбрать персонажа 
Enter - Выход
          """)
          ch = input("Ваш выбор: ")
          match ch:
                case '1':
                    name_personazh = input("Введите имя персонажа: ")

                    name_oryzhie = input("Введите имя оружия: ")
                    ves_oryzhie = int(input("Введите вес оружия: "))
                    prochnost_oryzhie = int(input("Введите прочность оружия: "))
                    pokaz_yron_oryzhie = int(input("Введите показатель урона оружия: "))
                    oryzhie = Oryzhie(name_oryzhie, ves_oryzhie, prochnost_oryzhie, pokaz_yron_oryzhie)

                    name_bronya = input("Введите имя брони: ")
                    ves_bronya = int(input("Введите вес брони: "))
                    prochnost_bronya = int(input("Введите прочность брони: "))
                    pokaz_zahita_bronya = int(input("Введите показатель защиты брони: "))
                    bronya = Bronya(name_bronya, ves_bronya, prochnost_bronya, pokaz_zahita_bronya)

                    name_aptechka = input("Введите имя аптечки: ")
                    ves_aptechka = int(input("Введите вес аптечки: "))
                    prochnost_aptechka = int(input("Введите прочность аптечки: "))
                    aptechka = Aptechka(name_aptechka, ves_aptechka, prochnost_aptechka)

                    count_personazh += 1
                    personazh[count_personazh] = Personazh(name_personazh, oryzhie, bronya, aptechka)
                    print(f"Персонаж {name_personazh} создан")

                case '2':
                    for k, v in personazh.items():
                         print(f"{k}: {v.name}")
                    ch3 = int(input("Ваш выбор: "))
                    nash_personazh = personazh[ch3]
                    while(True):
                         print("\n1.Использовать оружие")
                         print("2.Нанести урон персонажу")
                         print("3.Использовать аптечку")
                         print("4.Характеристики предметов")
                         print("Enter - Выход")

                         ch4 = input("Ваш выбор: ")
                         match ch4:
                            case '1': nash_personazh.oryzhie.use()
                            case '2': 
                                yron = int(input("Введите урон: "))
                                nash_personazh.bronya.use(yron)
                            case '3':
                                nash_personazh.use_aptechka()
                            case '4':
                                nash_personazh.vse_harakteristiki()
                            case '':
                                print("Выход из программы")
                                break
                            case _:
                                   raise ChoiceError("Такого выбора нет")
                case '':
                    print("Выход из программы")
                    break
                case _:
                    raise ChoiceError("такого выбора нет")
    except ProchnostError as e:
            print(f"Ошибка прочность: {e}")
    except VesError as e:
        print(f"Ошибка веса: {e}")
    except ChoiceError as e:
        print(f"Ошибка выбора: {e}")
    except Game_predmetError as e:
         print(f"Ошибка игрового предмета: {e}")
    except Exception as e:
         print(f"Ошибка: {e}")



                            
                                   




