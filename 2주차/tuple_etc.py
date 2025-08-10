#tuple 은 immutable 하다. + 정수,실수, 문자열, 튜플 모두 immutable 하다. 서랍장의값을 별개로 못바꿈
#tuple 은 list 와 비슷하지만, tuple 은 변경이 불가능하다.
## tuple 은 list 와 다르게 () 로 묶는다.
#tuple 은 list 와 다르게 , 로 구분한다.
t1=1,
print(type(t1)) # tuple 은 , 로 구분한다. , 가 없으면 int 로 인식한다.
#다만 인덱싱과 슬라이싱은 가능하다.
t2=(1,2,3)
print(t2[1:])
t1+t2 # tuple 은 + 연산을 할 수 있다.
print(t1+t2) # (1, 1, 2, 3) 왜냐하면 새로운 튜플이고, 기존튜플은 변하지않았기때문
t2=t1+t2
print(t2) #새로운 튜플을 지정한개념이기때문.

