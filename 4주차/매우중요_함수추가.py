def say_nickname(nickname):
    if nickname == "바보":
        return
    print(f"당신의 별명은 {nickname}입니다.") #혹은 print("당신의 별명은 {}입니다." 
    #혹은 print("당신의 별명은 %s입니다." % nickname)
    #return에서 빠져나오면 함수가 종료된다.
    
print(say_nickname("천재"))  # "당신의 별명은 천재입니다." 출력 + 함수에 값이없기 때문에 None 출력
say_nickname("바보")  # 함수가 종료되어 "당신의 별명은 바보입니다."는 출력되지 않음
say_nickname("영웅")  # "당신의 별명은 영웅입니다." 출력

#전역변수와 지역변수
#전역변수는 함수 밖에서 선언된 변수로, 모든 함수에서 접근할 수 있다.
#지역변수는 함수 안에서 선언된 변수로, 해당 함수 내에서만 접근할 수 있다.
#지역변수는 함수가 종료되면 메모리에서 사라진다.   
a=10  # 전역변수
def vartest(a):
    a=a+1  # 지역변수 a를 1 증가시킴
    print(a)

vartest(a)   # vartest 함수는 a를 1 증가시키지만, 전역변수 a는 변경되지 않음
print(a) # 전역변수 a는 여전히 10으로 남아 있음
#return을 사용하고, a값을 할당하지 않으면 함수가 종료되면 지역변수는 사라진다.
#global 키워드를 사용하여 전역변수를 함수 내에서 변경할 수 있다.
b=15  # 전역변수
def vartest2(b):
    b=b+1  # 전역변수 b를 1 증가시킴
    return b  # 지역변수 b를 반환

b=vartest2(b)  # vartest2 함수를 호출하여 b를 1 증가시킴
print(b)  # b는 이제 16이 됨
print(vartest2(b)) # vartest2 함수를 호출하여 b를 1 증가시킴
# vartest2 함수는 b를 1 증가시켜 17을 반환

c=[1, 2, 3]  # 전역변수
def vartest3(c):
    c=c.append(4)  # 전역변수 c에 4를 추가
vartest3(c)  # vartest3 함수를 호출하여 c에 4를 추가
print(c)  # c는 이제 [1, 2, 3, 4]가 됨
# append 메서드는 리스트에 요소를 추가하는 메서드로, 원본 리스트를 변경한다. mutable한(리스트,딕셔너리,집합) 자료형이기 때문에
# 따라서, append 메서드를 사용하면 전역변수 c가 변경된다.
#immutable한 자료형은 원본을 변경할 수 없기 때문에, append 메서드를 사용하면 새로운 리스트가 생성된다.(정수,실수,문자열,튜플),원본은 유지
print(c.append(5))  # None 출력, append 메서드는 반환값이 없기 때문에
print(c.pop())  # 5를 제거하고 출력, pop 메서드는 마지막 요소를 제거하고 그 값을 반환한다.
print(c.insert(0,10))  # 0번째 인덱스에 10을 추가, c는 이제 [10, 1, 2, 3]이 됨
#딕셔너리에서 전역변수와 지역변수 사용 예시
d={"name": "최지후", "age": 30} 
#집합에서 전역변수와 지역변수 사용 예시
e={1, 2, 3}