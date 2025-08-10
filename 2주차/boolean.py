#bool자료 True, False
#True, False는 대문자로 시작   
a=1==2  #1과 2가 같으면 True, 다르면 False
print(a)  # False 출력
type(a)  # a의 자료형은 bool
print(type(a))  # <class 'bool'> 출력
#값이 없으면 False, 값이 있으면 True, 다만 숫자형자료 1 은 True, 0은 False 대문자주의
a=[1,2,3,4,5]  # 리스트 a 생성
while a:  # while문은 False일 때 실행
    print(a)  # 이 코드는 실행되지 않음
    a.pop()  # 리스트 a에서 마지막 요소를 제거
    
if [1,2,3]:  # 리스트가 비어있지 않으면 True
    print("True")  # "True" 출력   
else:
    print("False")