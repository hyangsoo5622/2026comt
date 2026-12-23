a = int(input("3자리 2진수 입력: "))
result = (a // 100) * 4 + (a % 10) * 2 + (a % 10)
print(result)
