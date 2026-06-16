import json
import os

def save_habit(jsfile, habit):
    if not os.path.exists(jsfile):
        with open(jsfile, 'w', encoding='utf-8') as file:
            json.dump([], file)

    with open(jsfile, 'r', encoding='utf-8') as file:
        try:
            data = json.load(file)
        except json.JSONDecodeError:
            data = []
        

    if habit not in data:
        data.append(habit)
    
    with open(jsfile, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def load_from_json(jsfile):
    if not os.path.exists(jsfile):
        return []
        
    with open(jsfile, 'r', encoding='utf-8') as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []
