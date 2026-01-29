import random

com = random.randint(1, 100)  # 정답 숫자 생성
opp = []  # 1. 리스트를 while문 '밖'에서 초기화합니다.

print("👾 숫자 게임을 시작합니다 👾")
print("기회는 5번!!!")

while True:
    my = input("숫자를 입력하세요 (Q/q종료): ")

    # 종료 처리
    if my.lower() == "q":
        print("🕹 게임을 종료합니다 🕹")
        break

    try:
        num = int(my)
        opp.append(num)  # 2. 리스트에 입력한 숫자를 추가합니다.

        # 정답 체크
        if num > com:
            print("⬇️⬇️⬇️ DOWN ⬇️⬇️⬇️")
        elif num < com:
            print("⬆️⬆️⬆️ UP ⬆️⬆️⬆️")
        else:
            print("🎉🎉🎉 정답입니다 🎉🎉🎉")
            break

        # 3. 리스트의 길이를 체크하여 기회 소진 확인
        if len(opp) >= 5:
            print("😭😭 기회가 끝났습니다 😭😭")
            print(f"정답은 {com}이었습니다!")
            break

    except ValueError:
        print("1~100 사이의 숫자를 입력하지 않았습니다.")
        print("다시 입력해주세요.")
