a = int(input("첫번째 값:"))
b = int(input("두번째 값:"))
c = int(input("세번째 값:"))
square = a**2
rectangle = a*b
triangle = 1/2*a*b
parallelogram = a*b
trapezoid = c*((a+b)/2)
rectangularb = 2*a*b + 2*a*c + 2*b*c
cube = 6*a**2
R = max(a,b)
r = min(a,b)
circular = 3.14*(R**2-r**2)
print("출력: Square의 한 변의 길이는 ",a, "이고 넓이는",square)
print("출력: Rectangle의 가로",a,"세로",b, "이고 넓이는",rectangle)
print("출력: Triangle의 밑변 ",a, "높이",b, "이고 넓이는",triangle)
print("출력: Parallelogram의 밑변 ",a, "높이",b, "이고 넓이는",parallelogram)
print("출력: Trapezoid의 밑변 ",a, "윗변",b,"높이",c, "이고 넓이는",trapezoid)
print("출력: Rectangularb의 가로",a,"세로",b,"높이",c, "이고 넓이는",rectangularb)
print("출력: Cube의 한 변의 길이는 ",a, "이고 넓이는",cube)
print("출력: Circular의 큰 원의 반지름 ",R, "작은 원의 반지름",r,"이고 넓이는",circular)
