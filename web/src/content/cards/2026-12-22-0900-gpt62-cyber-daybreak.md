---
title: "오픈AI 'GPT-6.2 사이버' 공개…크롬 공략 시험 82.7%"
date: 2026-12-22T09:00:00+09:00
category: safety
sources:
  - name: OpenAI — Introducing GPT-6.2 Cyber
    url: https://openai.com/index/introducing-gpt-6-2-cyber
    published: 2026-12-21T21:25:00+00:00
  - name: X (@gdb)
    url: https://x.com/gdb/status/2135121554786975876
  - name: X (@eric_wallace_)
    url: https://x.com/eric_wallace_/status/2135117257256919244
  - name: Techmeme — OpenAI releases GPT-6.2 Cyber to select Daybreak customers
    url: https://www.techmeme.com/261221/p41#a261221p41
    published: 2026-12-21T21:25:00+00:00
tweet:
  author: Greg Brockman
  handle: gdb
  text: "we're working to create the best cyber models for not just finding bugs but for fixing them too. gpt-6.2 cyber (available in daybreak red) sets a new state-of-the-art for bug finding, including being a step function better at binary analysis (critical for analyzing and securing… https://t.co/GV5XDS9Iz4 pic.twitter.com/lxH9DvpAtV"
  url: https://x.com/gdb/status/2135121554786975876
---

오픈AI(OpenAI)가 12월 21일 보안 전용 모델 'GPT-6.2 사이버(GPT-6.2 Cyber)'를 공개했어요. 취약점을 찾아 실제로 공격 코드를 만들고, 그 버그를 고친 뒤 자기가 고친 패치가 버티는지까지 시험하는 모델이라고 소개했는데요. 누구나 쓰는 모델이 아니라, 심사를 거친 고객만 받는 '데이브레이크 레드(Daybreak Red)' 프로그램에서만 열려요. 아마존 베드록(Amazon Bedrock)으로도 쓸 수 있다고.

**얼마나 세졌어?**

오픈AI가 앞세운 숫자는 크롬 렌더러에서 임의 코드를 실행하는 과제를 모은 '익스플로잇벤치 플러스(ExploitBench Plus)'예요. GPT-6.2 사이버가 82.7%로 제미나이 티타늄(Gemini Titanium) 63.5%, 미토스(Mythos) 5.2의 36.5%를 앞섰고, 출력 토큰은 제미나이보다 5배 넘게 적게 썼다고 해요. 메모리 주소를 무작위로 섞는 ASLR 같은 방어 장치를 켠 환경에서도 성공률이 78.3%에서 75.4%로 2.9%포인트만 떨어졌는데, 전작 GPT-6 사이버는 같은 조건에서 13.7%포인트 떨어졌어요.

예전 보안 모델은 주로 소스 코드를 읽고 버그를 찾았다면, 이번엔 소스 없이 컴파일된 프로그램·펌웨어를 뜯어보는 '바이너리 분석'이 강점이에요. 오픈AI는 이를 "출시하는 것을 그대로 검사하라(scan what you ship)"고 표현했고, 공유기 펌웨어를 와이파이로 뚫는 문제나 방화벽 인증 우회를 약 두 시간 만에 찾은 사례를 들었어요. 발견한 문제는 개발사와 함께 고치는 중이라고.

**어디까지 믿어도 돼?**

점수는 대부분 오픈AI가 직접 잰 것이에요. 원격 공략 시험에서 GPT-6.2 사이버는 과제를 100% 끝냈고, 같은 시험의 GPT-6.3 아스트라는 0%였는데요. 일반 모델은 이런 요청을 거절하도록 만든 결과라는 게 오픈AI 설명이에요. 대신 계정 보안 강화, 오용 감시, 승인된 고객에게도 고위험 작업을 막는 장치를 붙였고, 널리 쓰이는 암호를 깨는 데 쓰이지 않게 하는 안전장치를 따로 뒀다고 밝혔어요. 오픈AI는 더 넓은 '데이브레이크 블루' 사용자에게도 GPT-6 아스트라·GPT-6.1 솔의 보안 요청 거절을 줄여 열고, 새해에 접근을 넓힐 계획이에요.
