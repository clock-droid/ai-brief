---
title: "시티즌랩 \"칸디루, 친구 요청 하나로 위챗 해킹…패널은 AI로 짠 듯\""
date: 2026-12-18T00:00:00+09:00
category: safety
sources:
  - name: "The Citizen Lab — BADFRIEND: Candiru's zero-click exploit against Android WeChat users"
    url: https://citizenlab.ca/research/candirus-zero-click-exploit-against-android-wechat-users/
  - name: Techmeme (Wired)
    url: https://www.techmeme.com/261217/p26#a261217p26
    published: 2026-12-17T12:30:00+00:00
  - name: CyberScoop
    url: https://cyberscoop.com/citizen-lab-candiru-vibecoding-ai-wechat-zero-click-exploit/
---

토론토대 시티즌랩(Citizen Lab)이 12월 17일, 이스라엘 스파이웨어 업체 칸디루(Candiru)가 만든 것으로 보이는 안드로이드 위챗(WeChat) '제로 클릭' 공격을 공개했어요. 피해자는 아무것도 누르지 않아도 되고, 위챗을 열기만 하면 공격자가 앱 권한 전체로 코드를 실행할 수 있었다고. 위챗·웨이신 월간 이용자는 14억 명이 넘어요.

**어떻게 뚫었어?**

입구는 친구 요청이에요. 서버 쪽 버그 2개와 앱 쪽 버그 4개를 엮어 악성 데이터를 넣고, 악성 다운로드를 대기시킨 뒤 앱의 웹 구성요소를 바꿔치기하는 방식이었어요. 앱 쪽 버그 하나는 위챗이 쓰는 오픈소스 암호화 데이터베이스 SQLCipher의 결함인데, 4월에 이미 고쳐진 것이었지만 위챗이 옛 버전을 쓰고 있었어요. 시티즌랩은 10월 1일 텐센트에 알렸고, 서버 쪽은 10월 8일, 앱은 10월 28일 정식 버전(8.0.80)에서 고쳐졌어요.

**AI는 어디에 나와?**

연구진은 이스라엘 서버에서 칸디루와 연결된 공격 관리 화면(패널)을 찾았는데, 화면 디자인과 장황한 로그로 볼 때 AI의 도움으로 짠 '바이브 코딩' 결과물로 보인다고 했어요. 그렇다면 상업 스파이웨어 업체가 대형 언어 모델을 쓴다는 첫 공개 흔적일 수 있다고. 패널 기록엔 이스라엘·핀란드·중국·예멘 번호를 겨냥한 시도가 남아 있었어요.

다만 AI가 얼마나 쓰였는지는 확인할 수 없다고 연구진 스스로 밝혔고, 이 패널은 고객용이 아니라 개발·시연용이었을 가능성이 높다고 봤어요. 연구진도 위챗 분석에 LLM을 썼다고 해요.
