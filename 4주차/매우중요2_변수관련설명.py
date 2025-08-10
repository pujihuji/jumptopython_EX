b=[1,2,3]
def vartest2(b):
    b=b.append(4)  # 전역변수 b에 4를 추가
vartest2(b)  # vartest2 함수를 호출하여 b에 4를 추가
print(b)  # b는 이제 [1, 2, 3, 4]가 됨
#하지만 함수 내 지역변수 b는 none값을 가짐, append 메서드는 반환값이 없기 때문에

b=[1,2,3]
def vartest3(b):
    b=b.pop()  # 전역변수 b에서 마지막 요소를 제거
    return b  # 제거된 '요소'(3)를 반환
b=vartest3(b)  # vartest3 함수를 호출하여 b에서 마지막 요소를 제거
print(b)  # b는 이제 3이 됨