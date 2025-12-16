# Файл: converter.py
# Автор: [Азербаева Динара] 
# Вариант: 2 (Стандартный конвертер v2)
# Программа для конвертации чисел между системами счисления: DEC, BIN, HEX.

def run_converter():
    """Основная функция для запуска конвертера систем счисления."""
    print("\n--- Конвертер систем счисления (DEC/BIN/HEX) ---")

    # 1. Запрос системы счисления
    mode = input("Выберите исходную систему (dec, bin, hex): ").strip().lower()
    
    # 2. Запрос числа
    number_str = input("Введите число для конвертации: ").strip()

    # 3. Обработка DEC
    if mode == 'dec':
        try:
            dec_number = int(number_str)
            print(f"\nРезультаты конвертации:")
            print(f"Двоичное (BIN): {bin(dec_number)[2:]}")
            print(f"Шестнадцатеричное (HEX): {hex(dec_number)[2:].upper()}")
        except ValueError:
            print("Ошибка: введено неверное десятичное число.")

    # 4. Обработка BIN
    elif mode == 'bin':
        try:
            dec_number = int(number_str, 2)
            print(f"\nРезультаты конвертации:")
            print(f"Десятичное (DEC): {dec_number}")
            print(f"Шестнадцатеричное (HEX): {hex(dec_number)[2:].upper()}")
        except ValueError:
            print("Ошибка: введено неверное двоичное число.")

    # 5. Обработка HEX
    elif mode == 'hex':
        try:
            dec_number = int(number_str, 16)
            print(f"\nРезультаты конвертации:")
            print(f"Десятичное (DEC): {dec_number}")
            print(f"Двоичное (BIN): {bin(dec_number)[2:]}")
        except ValueError:
            print("Ошибка: введено неверное шестнадцатеричное число.")

    # 6. Если введён неверный режим
    else:
        print("Ошибка: выбран неверный режим. Доступные режимы: dec, bin, hex.")

# Запуск программы, если файл выполняется напрямую
if __name__ == "__main__":
    run_converter()