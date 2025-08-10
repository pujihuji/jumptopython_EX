#set함수
s1=set([1,2,3,4,5])
s2=set([4,5,6,7,8]) 
print(type(s1))  # set 출력
print(s1)  # set 출력
s3=set("hello")  # 문자열을 set으로 변환
print(s3)  # set 출력 , 중복된 문자는 하나만 저장됨
s4=set()  # 빈 set 생성
listing=list(s1)  # set을 리스트로 변환하여 출력
print(listing)
print(s1.union(s2))  # 두 set의 합집합 |
print(s1.intersection(s2))  # 두 set의 교집합 &
print(s1.difference(s2))  # 두 set의 차집합 , -로도가능
print(s1.symmetric_difference(s2))  # 두 set의 대칭 차집합 
print(s1.issubset(s2))  # s1이 s2의 부분집합인지 확인
print(s1.issuperset(s2))  # s1이 s2의 상위집합인지 확인
print(s1.isdisjoint(s2))  # s1과 s2가 서로 겹치는 부분이 없는지 확인   
print(s1.add(6))  # set에 값 추가
print(s1)  # set 출력
print(s1 & s2)  # set의 교집합
print(s1 | s2)  # set의 합집합 shift+\=|
update =s1.update(s2)  # set에 s2의 값을 추가 , add와 다르게 중복된 값은 하나만 저장됨,여러값이 한꺼번에가능
print(s1)  # set 출력 , 중복은제거 