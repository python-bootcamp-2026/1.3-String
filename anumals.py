# Два хомяка в одном саду начали есть одну и ту же травинку с разных сторон. 
# Написать программу, которая выводит откусанные кусочки и определяет победителя.

string = input()   
piece = input()    
i = 0
while i < len(piece):
    n = int(piece[i])

    print(string[:n])
    string = string[n:]  

    if len(string) == 0:
        print("ПЕРВЫЙ")
        break

    i += 1

    if i >= len(piece):
        break

    n = int(piece[i])

    print(string[-n:])
    string = string[:-n]

    if len(string) == 0:
        print("ВТОРОЙ")
        break

    i += 1