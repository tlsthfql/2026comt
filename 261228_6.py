n = int(input())
k = int(input())
count = 0
for c in range(1, n + 1, 1):
    if c % k == 0:
        count = count + 1
print("N=" + str(n) + "이고 " + "K=" + str(k) + "이면 " + "Count는 " + str(count))
