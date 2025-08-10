#lambda함수  
# lambda 매개변수: 표현식
# lambda x: x + 10  # lambda 함수는 익명 함수로, 이름이 없는 함수를 정의할 때 사용합니다.
# lambda 함수를 사용하여 간단한 함수를 정의할 수 있습니다.  
x=11
a=[lambda x: x + 10, lambda x: x * 2, lambda x: x - 5]  # lambda 함수를 리스트에 저장

result_comprehension = [func(x) for func in a]
print(result_comprehension)
print(a[0](x)) # 첫 번째 lambda 함수를 호출하여 x에 10을 더함
