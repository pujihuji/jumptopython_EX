import pandas as pd
import requests
import matplotlib.pyplot as plt

# 1. API 호출: BTC-KRW의 최근 거래 내역 100건을 가져옵니다.
api_url = 'https://api.bithumb.com/public/transaction_history/BTC_KRW'
response = requests.get(api_url)
data = response.json()

# 2. DataFrame 생성 및 데이터 전처리
# API 응답의 'data' 키에 해당하는 리스트를 DataFrame으로 변환
df = pd.DataFrame(data['data'])

# 거래 시간(transaction_date)을 datetime 객체로 변환
df['transaction_date'] = pd.to_datetime(df['transaction_date'])

# 가격(price)을 숫자(numeric)로 변환
df['price'] = pd.to_numeric(df['price'])

# 시간을 기준으로 오름차순 정렬 (그래프가 시간에 따라 흐르게 하기 위함)
df = df.sort_values(by='transaction_date')


# 3. 데이터 시각화
plt.figure(figsize=(10, 6)) # 그래프 크기 설정
plt.plot(df['transaction_date'], df['price'])
plt.title('BTC/KRW Recent Price Trend')
plt.xlabel('Time')
plt.ylabel('Price (KRW)')
plt.grid(True) # 격자 표시
plt.tight_layout() # 그래프 요소가 겹치지 않게 배치
plt.show()