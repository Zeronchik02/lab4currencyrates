# (Здесь остается весь код функции get_nbu_rates из первой ветки)

def display_table(data):
    if not data:
        print("Немає даних для виведення.")
        return

    header = "| Код цифровий | Код літерний |          Назва валюти          | Офіційний курс |"
    separator = "-" * len(header)

    print(header)
    print(separator)

    for item in data:
        # Ручное выравнивание колонок через f-строки
        print(f"| {item['dig']:^12} | {item['lit']:^12} | {item['name']:<30} | {item['rate']:^14} |")


if __name__ == "__main__":
    exchange_rates = get_nbu_rates()
    if exchange_rates:
        display_table(exchange_rates)