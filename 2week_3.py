a = float(input("첫 번째 값 입력>> "))
b = float(input("두 번째 값 입력>> "))
c = float(input("세 번째 값 입력>> "))

square = a * a
rectangle = a * b
triangle = a * b / 2
parallelogram = a * b
trapezoid = c * (a + b) / 2
box = 2 * a * b + 2 * a * c + 2 * b * c
cube = 6 * a * a
R = max(a, b)
r = min(a, b)
ring = 3.14 * (R * R - r * r)

print("Square의 한 변의 길이는", a, "이고, 넓이는", square)
print("Rectangle의 가로", a, ", 세로", b, "이고, 넓이는", rectangle)
print("Triangle의 밑변", a, ", 높이", b, "이고, 넓이는", triangle)
print("Parallelogram의 밑변", a, ", 높이", b, "이고, 넓이는", parallelogram)
print("Trapezoid의 윗변", a, ", 아랫변", b, ", 높이", c, "이고, 넓이는", trapezoid)
print("Rectangular Box의 세 변", a, ",", b, ",", c, "이고, 겉넓이는", box)
print("Cube의 한 변의 길이는", a, "이고, 겉넓이는", cube)
print("Circular Ring의 바깥 반지름", R, ", 안쪽 반지름", r, "이고, 넓이는", ring)
