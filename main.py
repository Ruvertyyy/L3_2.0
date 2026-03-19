import random

class Character:
    def __init__(self, name):
        self.name = name
        self.happiness = 50
        self.money = 50
        self.energy = 100
        self.day = 1
        self.worked_today = False

    def stats(self):
        print(f"\nДень: {self.day} | Гроші: {self.money} | Щастя: {self.happiness} | Енергія: {self.energy}")

    def work(self):
        if self.energy < 20: return print("Немає енергії,поспіть :)")
        self.money +=random.randint(25, 50)
        self.energy -= random.randint(15, 25)
        self.happiness -= random.randint(5, 10)
        self.worked_today = True
        print(f"Ви попрацювали ")

    def fun(self):
        if self.money < 10: return print("Немає грошей,потрібно економити!")
        self.money -= random.randint(10, 20)
        self.happiness += random.randint(10, 25)
        self.energy -= random.randint(5, 15)
        print( f"Ви повеселилися :)")

    def sleep(self):
        if self.worked_today:
            pay = random.randint(30, 60)
            self.money -= pay
            print(f"Ви заплатили: {pay}")

        self.energy = min(100, self.energy + random.randint(20, 40))
        self.happiness -= 5
        self.day += 1
        self.worked_today = False
        print(f"Наступнй день={self.day}")

    def alive(self):
        return self.happiness > 0 and self.energy > 0


class Game:
    def __init__(self):
        self.p = Character(input("Імя персонажа: "))

    def run(self):
        while self.p.alive():
            if self.p.day > 30:
                print("Ураа ти вижив 30 днів!")
                break

            print("\n1 Робота  2 Розваги  3 Сон(наступний день)  4 Статистика  0 Вихід")
            c = input("> ")

            if c == "1": self.p.work()
            elif c == "2": self.p.fun()
            elif c == "3": self.p.sleep()
            elif c == "4": self.p.stats()
            elif c == "0": break
            else: print("Не спіши!")

            self.p.happiness = min(100, self.p.happiness)
            self.p.energy = min(100, self.p.energy)

        if not self.p.alive():
            print("Гра закінчена :(,Ви втратили всі гроші або енергію")


if __name__ == "__main__":
    Game().run()