# Импортируем функции других участников
from logic import show_habits, add_habit
from storage import load_from_json


def main():
    # Загружаем старые привычки при старте
    habits = load_from_json()

    while True:
        print("\n=== ТРЕКЕР ПРИВЫЧЕК ===")
        print("1. Показать мои привычки")
        print("2. Добавить новую привычку")
        print("3. Выйти из программы")

        choice = input("Выберите действие (1-3): ")

        if choice == "1":
            show_habits(habits)
        elif choice == "2":
            add_habit(habits)
        elif choice == "3":
            print("До свидания!")
            break
        else:
            print("Неверный ввод, попробуйте еще раз.")


if __name__ == "__main__":
    main()
