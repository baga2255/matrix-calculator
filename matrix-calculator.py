def Enter():
    str1 = int(input('Строки 1 матрицы: '))
    stl1 = int(input('Столбцы 1 матрицы: '))
    str2 = int(input('Строки 2 матрицы: '))
    stl2 = int(input('Столбцы 2 матрицы: '))
    return str1, stl1, str2, stl2

def matreks():
    str1, stl1, str2, stl2 = Enter()
    print("\nЗаполнение 1 матрицы:")
    matreks1 = [[int(input(f'Элемент 1 [{i+1}][{j+1}]: ')) for j in range(stl1)] for i in range(str1)]
    print("\nЗаполнение 2 матрицы:")
    matreks2 = [[int(input(f'Элемент 2 [{i+1}][{j+1}]: ')) for j in range(stl2)] for i in range(str2)] 
    return matreks1, matreks2, str1, stl1, str2, stl2

def print_matrix(matrix):
    for row in matrix:
        print(row)

char = input('Введите оператора (+, -, *, /): ')

matreks1, matreks2, str1, stl1, str2, stl2 = matreks()

if char == '+' or char == '-':
    if str1 == str2 and stl1 == stl2:
        if char == '+':
            rezult = [[matreks1[i][j] + matreks2[i][j] for j in range(stl1)] for i in range(str1)]
        elif char == '-':
            rezult = [[matreks1[i][j] - matreks2[i][j] for j in range(stl1)] for i in range(str1)]
        
        print(f'\nРезультат ({char}):')
        print_matrix(rezult)
    else:
        print('размеры матриц должны быть одинаковым')

elif char == '*':
    if stl1 == str2:
        rezult = [[sum(matreks1[i][k] * matreks2[k][j] for k in range(stl1)) for j in range(stl2)] for i in range(str1)]
        print('\nРезультат (*):')
        print_matrix(rezult)
    else:
        print('кол столбцов 1 и строк 2 должно равнятся')
else:
    print('Некорректный оператор')