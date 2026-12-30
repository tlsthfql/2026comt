money = int(input("시작하려면 500원을 투입하세요:"))
while money != 500:
    money = int(input("500원을 투입하세요: "))

homerun = 0
hit = 0
zone = [1,2,3,4,5,6,7,8,9]

for r in range(1,6):
    swing = int(input(f"{r}회 스윙 위치(1~9)를 입력하세요: ")) #이외의 숫자가 입력되면 다시 입력
    while swing < 1 or swing > 9:
        print("1~9 사이로 다시 입력하세요.")
        swing = int(input(f"{r}회 스윙 위치(1~9)를 입력하세요: "))
    
    import random
    pitch = random.choice(zone)
    print(f"투구 위치는 {pitch}이다. 스윙 위치는 {swing}이다.")
    
    if pitch == swing:
        print("홈런이다.")
        homerun = homerun + 1
    elif pitch - swing == 1 or pitch - swing == -1:
        print("안타이다.")
        hit = hit + 1
    else:
        print("헛스윙이다.")

print(f"게임 종료 안타 개수는 {hit}개이다. 홈런 개수는 {homerun}개이다.")
