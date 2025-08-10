#객체는 값과 행동 을 가지고 있다.
#객체는 속성과 메서드로 구성되어 있다.
#인스턴스는 클래스의 실체이다.클래스를 통해 만든 객체를 인스턴스라고 한다.
#클래스는 객체를 만들기 위한 청사진이다.

class Cookie: #클래스 첫글자는 대문자로 시작한다.
    lastname="쿠키"
    pass #클래스는 반드시 메서드가 있어야 한다. 메서드가 없으면 pass를 사용한다.

초코쿠키 = Cookie() #Cookie 클래스의 인스턴스를 생성한다. 인스턴스는 객체의 실체이다.
print(type(초코쿠키)) #<class '__main__.Cookie'> - Cookie 클래스의 인스턴스임을 확인한다.
print(초코쿠키.lastname) # 쿠키 클래스의 lastname 속성에 접근한다. 쿠키 클래스의 lastname 속성은 "쿠키"이다.
아몬드쿠키= Cookie() #Cookie 클래스의 또 다른 인스턴스를 생성한다.
print(type(아몬드쿠키)) #<class '__main__.Cookie'> - Cookie 클래스의 인스턴스임을 확인한다.

#클래스를 통한 계산기 만들기
class Calculator:  # 계산기 클래스 정의
    def __init__(self,first,second):  # 생성자 메서드, 인스턴스가 생성될 때 호출됨, 값을 입력하지않으면 클래스가 진행되지않음.
        self.first = first  # 첫 번째 숫자
        self.second = second  # 두 번째 숫자
    def setdata(self, first, second):  # 두 숫자를 설정하는 메서드, 맨처음 self 위치는 인스턴스 자신을 나타내는 매개변수(변수자체)
        self.first = first  # 첫 번째 숫자를 인스턴스 변수로 저장   
        self.second = second  # 두 번째 숫자를 인스턴스 변수로 저장
    def add(self):  # 두 숫자를 더하는 메서드    
        return self.first + self.second  # 인스턴스 변수 first와 second를 더하여 반환
    def sub(self):  # 두 숫자를 빼는 메서드
        return self.first - self.second  # 인스턴스 변수 first에서 second를 빼서 반환
    def mul(self):  # 두 숫자를 곱하는 메서드
        return self.first * self.second  # 인스턴스 변수 first와 second를 곱하여 반환
    def div(self):  # 두 숫자를 나누는 메서드   
        if self.second == 0:  # 두 번째 숫자가 0이면
            return "0으로 나눌 수 없습니다."  # 0으로 나눌 수 없다는 메시지 반환
        else:  # 두 번째 숫자가 0이 아니면
            return self.first / self.second  # 인스턴스 변수 first를 second로 나누어 반환
a= Calculator(10,20)  # Calculator 클래스의 인스턴스 생성
b= Calculator(30,40)  # 또 다른 Calculator 클래스의 인스턴스 생성
a.setdata(10, 20)  # a 인스턴스에 10과 20을 설정
b.setdata(30, 40)  # b 인스턴스에 30과 40을 설정

print(a.first, a.second)  # a 인스턴스의 first와 second 출력: 10 20
print(b.first, b.second)  # b 인스턴스의 first와 second 출력: 30 40
print(a.add())  # a 인스턴스의 add 메서드 호출: 30
print(b.sub())  # b 인스턴스의 sub 메서드 호출: -10
print(b.div())  # b 인스턴스의 div 메서드 호출: 0.75
print(a.mul())  # a 인스턴스의 mul 메서드 호출: 200

#클래스의 상속성
class MoreCalculator(Calculator):  # Calculator 클래스를 상속받는 MoreCalculator 클래스 정의
    def pow(self):  # 거듭제곱을 계산하는 메서드
        print(f"first: {self.first}, second: {self.second}") # <-- 이 줄을 추가해주세요!
        return self.first ** self.second  # 인스턴스 변수 first의 second 거듭제곱을 반환
    
a=MoreCalculator(4,2)  # MoreCalculator 클래스의 인스턴스 생성
print(a.pow())  # a 인스턴스의 pow 메서드 호출  # 16, 4의 2제곱
    
    