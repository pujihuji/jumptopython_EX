money = True
if money:  # money가 True일 때 실행
    print("택시를 타고 가라")  # "택시를 타고 가라" 출력                        
else:  # money가 False일 때 실행
    print("걸어가라")  # "걸어가라" 출력        
# if문은 조건이 True일 때 실행되는 코드 블록을 정의합니다.
# if문은 조건이 False일 때 실행되는 코드 블록을 정의합니다. 
#들여쓰기는 if문과 else문을 구분하는 중요한 요소입니다.

x,y=2,3  # x는 2, y는 3으로 초기화
# x와 y를 비교하여 조건에 따라 다른 코드를 실행합니다.
if x < y:  # x가 y보다 작을 때 실행
    print("x는 y보다 작다")  # "x는 y보다 작다" 출력        
else:  # x가 y보다 크거나 같을 때 실행
    print("x는 y보다 크거나 같다")  # "x는 y보다 크거나 같다" 출력

money=input("돈이 있습니까?")  # money는 문자열로 입력받음
money=int(money)  # money를 정수로 변환
card=input("카드유무(True of false)")  # card는 True로 초기화
 #혹은 card=int(card) #card=bool(card)로 불리언역할가능 # card를 정수로 변환
card=card.lower() == 'true'
if money >= 3000 or card:  # money가 3000 이상이거나 card가 True일 때 실행
    print("택시를 타고 가라")  # "택시를 타고 가라" 출력
else:  # money가 3000 미만이고 card가 False일 때 실행       
    print("걸어가라")  # "걸어가라" 출력
# or 연산자는 두 조건 중 하나라도 True이면 전체 조건이 True가 됩니다. 