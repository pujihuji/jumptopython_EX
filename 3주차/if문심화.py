pocket=['paeper', 'cellphone', 'money'] # pocket 리스트 
if 'money' in pocket:  # pocket에 'money'가 있으면 실행
    print("택시를 타고 가라")  # "택시를 타고 가라" 출력
else:  # pocket에 'money'가 없으면 실행
    print("걸어가라")  # "걸어가라" 출력
# # in 연산자는 리스트나 문자열에 특정 값이 포함되어 있는지 확인합니다
# # if문은 조건이 True일 때 실행되는 코드 블록을 정의합니다.
# # else문은 조건이 False일 때 실행되는 코드 블록을 정의합니다.
# # 들여쓰기는 if문과 else문을 구분하는 중요한 요소입니다.
# # pocket 리스트에 'money'가 포함되어 있는지 확인하고, 그에 따라 다른 메시지를 출력합니다.
# # 'money'가 pocket에 있으면 "택시를 타고 가라"를 출력하고, 없으면 "걸어가라"를 출력합니다.
#pass # pass 는 아무것도 하지않는 명령어, if문에서 아무것도 하지않을때 사용
#if elif else문
score = 70  # score 변수에 70을 할당        
if score >= 90:  # score가 90 이상일 때 실행
    print("A")  # "A" 출력
elif score >= 80:  # score가 80 이상일 때 실행
    print("B")  # "B" 출력
elif score >= 70:  # score가 70 이상일 때 실행 
    print("C")  # "C" 출력
else : # score가 70 미만일 때 실행
    print("D")  # "D" 출력

credits= 10
message = "수강신청 가능" if credits >= 10 else "수강신청 불가능"  # credits가 10 이상이면 "수강신청 가능", 아니면 "수강신청 불가능"
print(message)  # "수강신청 가능" 출력  
# # if-else 표현식은 조건에 따라 다른 값을 선택하는 간단한 방법입니다.
# # if-else 표현식은 조건이 True일 때 첫 번째 값을, False일 때 두 번째 값을 반환합니다.
# # 이 예제에서는 credits가 10 이상이면 "수강신청 가능", 그렇지 않으면 "수강신청 불가능"을 반환합니다.  
# # if-else 표현식은 간단한 조건부 로직을 구현할 때 유용합니다.
