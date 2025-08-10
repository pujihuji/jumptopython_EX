test_list = [1, 2, 3, 4, 5]
for i in test_list: 
    print(i)  # 1, 2, 3, 4, 5 - 리스트의 각 요소를 순회하며 출력한다.   
for i in range(1, 6):
    print(i)  # 1, 2, 3, 4, 5 - range() 함수를 사용하여 1부터 5까지의 숫자를 출력한다.
for i in range(1, 6, 2):
    print(i)  # 1, 3, 5 - range() 함수의 세 번째 인자를 사용하여 2씩 증가하는 숫자를 출력한다.
for i in range(5, 0, -1):
    print(i)  # 5, 4, 3, 2, 1 - range() 함수의 세 번째 인자를 사용하여 -1씩 감소하는 숫자를 출력한다.
for i in range(1, 6):
    if i == 3:
        continue  # 3을 건너뛴다.
    print(i)  # 1, 2, 4, 5 - 3은 출력되지 않는다.   
for i in range(1, 6):
    if i == 3:
        break  # 3에서 반복을 중단한다.
    print(i)  # 1, 2 - 3은 출력되지 않는다. 반복이 중단되었기 때문이다. 
for i in range(1, 6):
    if i == 3:
        pass  # 아무 작업도 하지 않는다.
    print(i)  # 1, 2, 3, 4, 5 - 3도 출력된다. pass는 아무 작업도 하지 않기 때문이다.
for i in range(1, 6):   
    if i == 3:
        print("Found 3, skipping rest of loop")  # 3을 찾았을 때 메시지를 출력한다.
        continue  # 3을 건너뛴다.
    print(i)  # 1, 2, Found 3, skipping rest of loop, 4, 5 - 3은 건너뛰고 나머지 숫자를 출력한다.   
for i in range(1, 6):
    if i == 3:
        print("Found 3, breaking loop")  # 3을 찾았을 때 메시지를 출력한다.
        break  # 3에서 반복을 중단한다.
    print(i)  # 1, 2, Found 3, breaking loop - 3은 출력되지 않는다. 반복이 중단되었기 때문이다. 
for i in range(1, 6):   
    if i == 3:
        print("Found 3, doing nothing")  # 3을 찾았을 때 메시지를 출력한다.
        pass  # 아무 작업도 하지 않는다.
    print(i)  # 1, 2, Found 3, doing nothing, 3, 4, 5 - 3도 출력된다. pass는 아무 작업도 하지 않기 때문이다.    
for i in range(1, 6):
    if i == 3:
        print("Found 3, skipping rest of loop")  # 3을 찾았을 때 메시지를 출력한다.
        continue  # 3을 건너뛴다.
    print(i)  # 1, 2, Found 3, skipping rest of loop, 4, 5 - 3은 건너뛰고 나머지 숫자를 출력한다.


marks=[90, 80, 70, 60, 50]  # 학생들의 점수 리스트
for i in marks:  # 점수 리스트를 순회하며
    if i >= 80:  # 점수가 80 이상이면
        print(" %d 합격"  %i)  # "합격"을 출력한다. #f-string을 통해서도 같은결과 가능!! f"{i} 합격"
    else:  # 그렇지 않으면
        print("불합격")  # "불합격"을 출력한다.

for i in range(1, 6):
    print(i,end=" ")  # 1부터 5까지의 숫자를 출력하며, 각 숫자 사이에 " "을 추가한다. 줄바꿈은 \n

a=[1, 2, 3, 4, 5]  # 리스트 a 생성
result=[num*3 for num in a if num%2==0]  # 리스트 a의 각 요소를 3배로 곱하되, 짝수인 경우에만 포함한다.
print(result)  # [6, 12] - 짝수인 2와 4의 3배인 6과 12가 포함된 리스트를 출력한다.