n = int(input("n*n*n에서 n의 값 입력:"))

cube = n ** 3
total= cube * 6
sticker = 6 * n * n
hide = total - sticker

print(f"{n}*{n}*{n} 로 구성된 큐브의 전체 개수는 {cube}개 입니다.")
print(f"{n}*{n}*{n} 로 구성된 큐브의 전체 조각의 면수는 {total}개 입니다.")
print(f"{n}*{n}*{n} 로 구성된 큐브의 숨겨진 조각의 면수는 {hide}개 입니다.")
print(f"{n}*{n}*{n} 로 구성된 큐브의 보이는 면에 스티커를 붙이기 위한 스티커 개수는 {sticker}개 입니다.")
