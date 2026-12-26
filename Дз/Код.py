class Animal:
    """Класс, содержащий информацию о животном."""

    def __init__(
        self,
        name="Неизвестно",
        animal_class="Неизвестен",
        average_weight=1
    ):
        self.__name = "Неизвестно"
        self.__animal_class = "Неизвестен"
        self.__average_weight = 1
        self.set_name(name)
        self.set_animal_class(animal_class)
        self.set_average_weight(average_weight)

    def set_name(self, name):
        if name and name.strip():
            self.__name = name.strip()
        else:
            print("Название не должно быть пустым!")

    def set_animal_class(self, animal_class):
        if animal_class and animal_class.strip():
            self.__animal_class = animal_class.strip()
        else:
            print("Класс животного не должен быть пустым!")

    def set_average_weight(self, weight):
        if weight > 0:
            self.__average_weight = weight
        else:
            print("Вес должен быть больше нуля!")

    def get_name(self):
        return self.__name

    def get_animal_class(self):
        return self.__animal_class

    def get_average_weight(self):
        return self.__average_weight

    def show_info(self):
        print(f"Название: {self.__name}")
        print(f"Класс: {self.__animal_class}")
        print(f"Средний вес: {self.__average_weight} кг")

    def increase_weight(self, amount):
        if amount > 0:
            self.__average_weight += amount
            print("Вес увеличен.")
        else:
            print("Значение должно быть больше нуля!")

    def decrease_weight(self, amount):
        if amount > 0 and self.__average_weight - amount > 0:
            self.__average_weight -= amount
            print("Вес уменьшен.")
        else:
            print("Некорректное значение!")


class Menu:
    """Класс для работы с меню."""

    def __init__(self, animals):
        self.__animals = animals
        self.__current_animal = animals[0]

    def run(self):
        end = False
        while not end:
            print(f"\nТекущее животное: {self.__current_animal.get_name()}")
            print("МЕНЮ:")
            print("1. Показать информацию")
            print("2. Изменить название")
            print("3. Изменить класс животного")
            print("4. Изменить средний вес")
            print("5. Увеличить вес")
            print("6. Уменьшить вес")
            print("7. Выбрать животное")
            print("0. Выход")

            choice = input("Выберите действие: ")

            if choice == "1":
                self.__current_animal.show_info()
            elif choice == "2":
                name = input("Введите новое название: ")
                self.__current_animal.set_name(name)
            elif choice == "3":
                animal_class = input("Введите новый класс: ")
                self.__current_animal.set_animal_class(animal_class)
            elif choice == "4":
                weight = float(input("Введите новый вес: "))
                self.__current_animal.set_average_weight(weight)
            elif choice == "5":
                amount = float(input("На сколько увеличить вес: "))
                self.__current_animal.increase_weight(amount)
            elif choice == "6":
                amount = float(input("На сколько уменьшить вес: "))
                self.__current_animal.decrease_weight(amount)
            elif choice == "7":
                print("Список животных:")
                for i in range(len(self.__animals)):
                    print(f"{i + 1}. {self.__animals[i].get_name()}")
                number = int(input("Выберите животное: "))
                if 1 <= number <= len(self.__animals):
                    self.__current_animal = self.__animals[number - 1]
                else:
                    print("Такого животного нет!")
            elif choice == "0":
                print("Работа программы завершена.")
                end = True
            else:
                print("Неверная команда!")


def main():
    animal1 = Animal()
    animal2 = Animal("Лев", "Млекопитающее", 190)

    print("Первое животное:")
    animal1.show_info()

    print("\nВторое животное:")
    animal2.show_info()

    animal1.set_name("Кошка")
    animal1.set_animal_class("Млекопитающее")
    animal1.set_average_weight(4)

    animal1.increase_weight(1)
    animal1.decrease_weight(1)

    print("\nИзменённые данные:")
    animal1.show_info()

    menu = Menu([animal1, animal2])
    menu.run()


if __name__ == "__main__":
    main()
