# Телефонная книга 
phonebook = []

def add_contact(name, phone, email, group):
    phonebook.append({"name": name, "phone": phone, "email": email, "group": group})

def search_by_name(name):
    return [c for c in phonebook if c["name"].lower() == name.lower()]

def show_by_group(group):
    return [c for c in phonebook if c["group"].lower() == group.lower()]

def delete_contact(name):
    for i, c in enumerate(phonebook):
        if c["name"].lower() == name.lower():
            return phonebook.pop(i)

# Тест
add_contact("Иван", "123", "ivan@mail.ru", "Друзья")
add_contact("Анна", "456", "anna@mail.ru", "Работа")
print("Поиск Ивана:", search_by_name("Иван"))
print("Группа Друзья:", show_by_group("Друзья"))
delete_contact("Иван")
print("После удаления:", phonebook)

# Анализ успеваемости
students = [
    {"name": "Иван", "grades": [4, 5, 3, 5, 4]},
    {"name": "Анна", "grades": [5, 5, 5, 4, 5]},
    {"name": "Петр", "grades": [3, 3, 4, 3, 4]}
]

analysis = {s["name"]: {
    "средний": sum(s["grades"]) / len(s["grades"]),
    "макс": max(s["grades"]),
    "мин": min(s["grades"]),
    "пятерок": s["grades"].count(5)
} for s in students}
print("\nАнализ успеваемости:", analysis)

# Инвентаризация
inventory = {
    "фрукты": {"яблоки": {"price": 80, "quantity": 50}, "бананы": {"price": 60, "quantity": 30}},
    "овощи": {"картофель": {"price": 40, "quantity": 100}, "морковь": {"price": 50, "quantity": 70}}
}

def show_category(cat):
    return inventory.get(cat, "Категория не найдена")

def buy_product(cat, prod, qty):
    if cat in inventory and prod in inventory[cat] and inventory[cat][prod]["quantity"] >= qty:
        inventory[cat][prod]["quantity"] -= qty
        return f"Куплено {qty} {prod}"
    return "Ошибка покупки"

def total_value():
    return sum(p["price"] * p["quantity"] for cat in inventory for p in inventory[cat].values())

print("\nФрукты:", show_category("фрукты"))
print(buy_product("фрукты", "яблоки", 10))
print("Общая стоимость:", total_value())

# Генераторы словарей
words = ["кот", "собака", "слон"]
print("\nДлина слов:", {w: len(w) for w in words})

keys, values = ["a", "b"], [1, 2]
print("Из списков:", dict(zip(keys, values)))

text = "hello"
freq = {ch: text.count(ch) for ch in set(text)}
print("Частота:", freq)

inv = {}
for ch, f in freq.items():
    inv.setdefault(f, []).append(ch)
print("Инвертированная частота:", inv)