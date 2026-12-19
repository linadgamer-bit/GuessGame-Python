
import random


class GuessGame:
    def __init__(self):
        self.secret_number = random.randint(1, 20)
        self.attempts = 5

    def ask_number(self):
        while True:
            try:
                number = int(input("Введи число от 1 до 20: "))

                if 1 <= number <= 20:
                    return number
                else:
                    print("Введи число от 1 до 20!")

            except ValueError:
                print("Ошибка! Нужно ввести целое число.")

    def check_number(self, num):
        if num == self.secret_number:
            print("Ты угадал!")
            return True

        elif num < self.secret_number:
            print("Моё число больше!")

        else:
            print("Моё число меньше!")

        return False

    def start(self):
        print("=== ИГРА УГАДАЙ ЧИСЛО ===")
        print("Привет! Я загадал число от 1 до 20.")
        print(f"У тебя {self.attempts} попыток.")

        for i in range(1, self.attempts + 1):
            print(f"\nПопытка {i}:")
            number = self.ask_number()

            if self.check_number(number):
                return

        print("\nПопытки закончились!")
        print(f"Я загадывал число: {self.secret_number}")


game = GuessGame()
game.start()
