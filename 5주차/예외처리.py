#오류 처리
#try except else finally 구문을 사용하여 오류를 처리할 수 있다.
#try:   # 오류가 발생할 수 있는 코드
#    pass  # 오류가 발생하지 않으면 실행되는 코드
#except 'Exception' as e:  # 오류가 발생하면 실행되는 코드    
#    print(f"오류가 발생했습니다: {e}")  # 오류 메시지를 출력
#else:  # 오류가 발생하지 않으면 실행되는 코드  
#    print("오류가 발생하지 않았습니다.")  # 오류가 발생하지 않았다는 메시지를 출력
#finally:  # 오류가 발생하든 발생하지 않든 항상 실행되는 코드
#    print("프로그램이 종료됩니다.")  # 프로그램 종료 메시지를 출력 
try:
    f=open('없는파일.txt','r') #없는 파일을 열려고 시도한다. 이때 오류가 발생할 수 있다.
except ZeroDivisionError as e: #ZeroDivisionError는 0으로 나누기 오류를 처리하는 예외 '클래스'이다.
    print(f"오류가 발생했습니다: {e}")
except FileNotFoundError as e: #FileNotFoundError는 파일을 찾을 수 없는 오류를 처리하는 예외 '클래스'이다.
    print(f"파일을 찾을 수 없습니다: {e}")    
else:
    print("오류가 발생하지 않았습니다.")
finally:
    print("프로그램이 종료됩니다.") #중간에 오류가 발생하더라도 이 코드는 항상 실행됩니다.
#예외를 발생시키는 raise 구문을 사용하여 오류를 강제로 발생시킬 수 있다.

