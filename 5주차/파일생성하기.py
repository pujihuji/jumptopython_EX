#파일쓰기 모드
f=open("새파일.txt","w", encoding='UTF-8') #w는 쓰기모드, a는 추가모드, r은 읽기모드
# 파일을 열 때는 반드시 인코딩을 지정해야 한다. 한글은 UTF-8 인코딩을 사용한다.
f.write("안녕하세요, 파이썬 파일 입출력입니다.\n") #파일에 문자열을 쓴다.
for i in range(1,11):
    data = str(i) + " 번째 줄입니다.\n"  #i는 1부터 10까지의 숫자

    f.write(str(data))
f.close() #파일을 닫는다.
# 파일을 열 때는 반드시 닫아야 한다.

# 파일 읽기 모드
f = open("새파일.txt", "r", encoding='UTF-8')  # r은 읽기모드
while True:  # 무한 루프
    line = f.readline()  # 한 줄씩 읽어온다.
    if not line:  # 읽어온 줄이 없으면(=false 값이면)
        break  # 루프를 종료한다.
    print(line.strip())  # 읽어온 줄을 출력한다. #줄바꿈을 제거 하려면 line.strip()을 사용한다.
# readline() 메서드는 파일에서 한 줄씩 읽어오는 메서드이다.
f.close()  # 파일을 닫는다.