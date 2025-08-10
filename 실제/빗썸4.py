import pandas as pd
import requests
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from datetime import datetime, timedelta

# 1. API 호출: BTC-KRW의 6시간봉(6h) 데이터를 가져옵니다.
#    - Bithumb API는 4시간봉을 직접 지원하지 않아, 6시간봉을 사용합니다.
api_url = 'https://api.bithumb.com/public/candlestick/BTC_KRW/6h'
response = requests.get(api_url)
data = response.json()

# 2. DataFrame 생성 및 전처리
#    - 캔들스틱 데이터는 리스트 형태로 반환되므로 컬럼명을 직접 지정합니다.
df = pd.DataFrame(data['data'], columns=['timestamp', 'open', 'close', 'high', 'low', 'volume'])

#    - 타임스탬프를 datetime 객체로 변환 (밀리초 단위라서 1000으로 나눔)
df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')

#    - 가격 데이터 컬럼을 숫자로 변환
for col in ['open', 'close', 'high', 'low', 'volume']:
    df[col] = pd.to_numeric(df[col])

#    - 인덱스를 timestamp로 설정하여 그래프를 보기 좋게 만듭니다.
df.set_index('timestamp', inplace=True)

# 3. 데이터 필터링: 최근 한 달(약 30일) 데이터만 남기기
end_date = datetime.now()
start_date = end_date - timedelta(days=30)
df_filtered = df.loc[start_date:end_date]


# 3. 데이터 시각화 및 Y축 설정
plt.figure(figsize=(12, 7))

#    - 일봉 데이터의 종가(close)를 그래프로 그립니다.
plt.plot(df.index, df['close'], color='blue')

#    - Y축 단위를 전체 숫자로 표시하고, 쉼표(,)를 추가합니다.
def comma_formatter(x, pos):
    return f'{x:,.0f}'

formatter = ticker.FuncFormatter(comma_formatter)
plt.gca().yaxis.set_major_formatter(formatter)

plt.title('BTC/KRW 6-Hour Price Trend (Recent Month)', fontsize=16)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Price (KRW)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()