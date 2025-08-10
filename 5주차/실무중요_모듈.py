if __name__=="__main__": # 이 파일이 메인 모듈로 실행될 때만 아래 코드를 실행한다.

#파일 위치 찾기
    import os
    import sys
    print("파일 위치:", os.path.abspath(__file__))  # 현재 파일의 절대 경로 출력
    print("현재 작업 디렉토리:", os.getcwd())  # 현재 작업 디렉토리 출력
    print("모듈 경로:", sys.path)  # 모듈 검색 경로 출력

a='한글'
b=a.encode('utf-8')
print(b,"입니다")
print(b.decode('utf-8'))