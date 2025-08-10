# 두 수를 입력받아 덧셈, 뺄셈, 곱셈, 나눗셈, 몫, 나머지, 거듭제곱을 계산하는 프로그램
def adds(a,b):
    return a + b    
def subs(a,b):
    return a - b
def muls(a,b):
    return a * b
def divs(a,b):
    return a / b    
def mod(a,b):
    return a % b
def div(a,b):
    return a // b
def power(a,b):
    return a ** b
def main():
    a, b = map(int, input("두 수를 입력하세요: ").split())
    print(f"덧셈: {adds(a, b)}")
    print(f"뺄셈: {subs(a, b)}")
    print(f"곱셈: {muls(a, b)}")
    print(f"나눗셈: {divs(a, b)}")
    print(f"몫: {div(a, b)}")
    print(f"나머지: {mod(a, b)}")
    print(f"거듭제곱: {power(a, b)}")
main() #이걸 작성해야 시각적으로 실행이 됩니다, print문을 작성하면 함수의 리턴값에 대해 출력하기때문에 none이 출력됩니다. 
#함수내에 print문이 있으면 함수가 실행될 때마다 출력이 됩니다.
# 이 프로그램은 두 수를 입력받아 다양한 산술 연산을 수행합니다.

def add(a, b):
    print("%d, %d의 합은 %d입니다." % (a, b, a + b))  # a와 b의 합을 출력
add(3, 4)  # add 함수를 호출하여 3과 4의 합을 출력합니다.

def sub(a, b):
    return a - b  # a와 b의 차이를 반환하는 함수
result = sub(10, 5)  # sub 함수를 호출하여 10과 5의 차이를 계산
print(result)  # 차이를 출력합니다. 

#입력값이 몇 개가 될지모를때는 *def add_all(*args):
def add_all(*args):
    total = 0  # 합계를 저장할 변수 초기화
    for num in args:  # 입력된 모든 숫자를 순회하며
        total += num  # 각 숫자를 합계에 더함
    return total  # 최종 합계를 반환
args = add_all(1, 2, 3, 4, 5)  # 여러 숫자를 입력하여 합계를 계산
print(add_all(args))  # 합계를 출력합니다.
#키형태로 입력값이 몇 개가 될지 모를 때는 **def add_all(**kwargs): , 딕셔너리형태로 받음
def add_all(**kwargs):
    total = 0  # 합계를 저장할 변수 초기화
    for key, value in kwargs.items():  # 입력된 모든 키-값 쌍을 순회하며
        total += value  # 각 값(value)을 합계에 더함
    return total  # 최종 합계를 반환
#리턴 값은 언제나 하나입니다., 두개가 작성된 경우 먼저나온 값이 리턴됩니다.