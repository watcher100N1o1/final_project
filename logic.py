from storage.py import save_habit, load_from_json

def show_habits(jsfile):
    habits = load_from_json(jsfile)
    if habits:
        print('\nСписок ваших привычек:')
        print(*habits, sep='\n• ')
    else:
        print('\nСписок выших привычек пуст')


def add_habit(jsfile):
    print('\nНазовите привычку:')
    habit = input('> ').strip()
    habits = load_from_json(jsfile)
    if habit in habits:
        print('\nДанная привычка уже создана')
        return
    else:
        save_habit(jsfile,habit)
        print('\nПривычка добавлена')