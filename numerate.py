# Вводится строка, затем шаг среза, затем начальное значение нумерации.
# Вывод формата: Буква под номером <номер> — это <буква>.

string = input()
between = int(input())
number = int(input())

for i, letter in enumerate(string[::between]):
    print(f'Буква под номером {i + number} — это {letter}.')
