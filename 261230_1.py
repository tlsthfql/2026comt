age = int(input("나이를 입력하세요:"))

if age >=16:
    print("야간 대여 가능")
    
elif 10 <= age < 16:
    isP = input("보호자 동반인가요?(o/x): ")
    if isP == 'o':
        print("야간 대여 가능")
    else:
        print("야간 대여 불가")
else:
    print("야간 대여 불가")


if age >= 16:
    import random
    result = random.choice(["앞면", "뒷면"])
    print("동전 결과:", result)
    
    if result == "앞면":
        print("당첨, 대여료 무료")
    else:
        print("꽝, 대여료 1000원")
