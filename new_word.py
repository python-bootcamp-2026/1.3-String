# Сравнивая буквы двух одинаковых по размеру строк, стоящих на одинаковых местах, выбирайте ту, что больше по алфавиту.

first = input()
second = input()
result = ""
for i in range(len(first)):
    if first[i] > second[i]:
        result += first[i]
    else:
        result += second[i]
print(result)
