import requests  # HTTP 요청을 보내 외부 데이터를 가져오기 위한 라이브러리 
import re        # 정규표현식을 사용하여 텍스트 데이터에서 필요한 부분만 추출하기 위한 라이브러리 
import time      # 프로그램 실행 속도 조절 및 대기를 위한 라이브러리 
import datetime  # 현재 날짜와 시간을 확인하기 위한 라이브러리 
import telepot   # 텔레그램 봇 API를 간편하게 사용하기 위한 라이브러리 

telegram_id = '730238165'  # 메시지를 받을 사용자의 고유 식별 번호(Chat ID) 설정
my_token = '8725076847:AAH-IyftP1Tt-v6xAe3x0Y9UHQrZ3Thcs0k' # 봇 권한 인증을 위한 비밀번호(Token) 설정
 
bot = telepot.Bot(my_token) # 설정한 토큰을 사용하여 텔레그램 봇 객체 생성

def getWeather(): # 날씨 정보를 가져와서 문자열로 정리하는 함수 정의
    url = "http://www.kma.go.kr/wid/queryDFSRSS.jsp?zone=4139054000" # 기상청의 특정 지역 RSS 날씨 주소
    response = requests.get(url) # 설정한 URL에 접속하여 날씨 데이터 응답 받기

    time = re.findall(r'<hour>(.+?)</hour>',response.text) # 데이터 중 시간 정보만 모두 찾아 리스트로 저장
    temp = re.findall(r'<temp>(.+)</temp>',response.text) # 데이터 중 온도 정보만 모두 찾아 리스트로 저장
    humi = re.findall(r'<reh>(.+?)</reh>',response.text) # 데이터 중 습도 정보만 모두 찾아 리스트로 저장
    wfKor = re.findall(r'<wfKor>(.+?)</wfKor>',response.text) # 데이터 중 날씨 상태(한국어) 정보만 찾아 리스트로 저장
    text = "" # 최종적으로 보낼 메시지를 담을 빈 문자열 생성
    for i in range(8): # 향후 8개 타임슬롯(약 24시간)의 데이터를 반복 처리
        text = text + "(" + str(time[i]) + "시 " # 메시지에 시간 정보 추가
        text = text + str(temp[i]) + "C " # 메시지에 온도 정보 추가
        text = text + str(humi[i]) + "% " # 메시지에 습도 정보 추가
        text = text + str(wfKor[i]) + ")" # 메시지에 날씨 상태 정보 추가
    
    return text # 완성된 전체 날씨 문자열 반환

try: # 프로그램 실행 중 예외 상황을 처리하기 위한 블록 시작
    while True: # 중단하기 전까지 무한히 반복 실행
        now = datetime.datetime.now() # 현재 시스템의 실시간 날짜와 시간 가져오기
        hms = now.strftime('%H:%M:%S') # 시간을 '시:분:초' 형태로 변환하여 저장
        print(hms) # 현재 시간을 콘솔 창에 출력하여 확인
        if hms == "20:15:50": # 현재 시간이 저녁 8시 15분 50초가 되면 아래 내용 실행
            msg = getWeather() # 날씨 정보를 가져오는 함수를 실행하여 결과 저장
            print(msg) # 가져온 날씨 내용을 콘솔 창에 출력
            bot.sendMessage(chat_id = telegram_id, text = msg) # 설정된 ID의 텔레그램 대화방으로 메시지 전송
        
        time.sleep(1.0) # 1초 동안 프로그램 실행을 멈추고 대기
    
except KeyboardInterrupt: # 사용자가 'Ctrl+C'를 눌러 강제 종료했을 때 처리
    pass # 특별한 오류 메시지 없이 깔끔하게 종료