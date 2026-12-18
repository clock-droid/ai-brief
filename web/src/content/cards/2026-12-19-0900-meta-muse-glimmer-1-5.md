---
title: "메타 오픈 모델 '글리머 1.5', 30B로 DeepSWE 74.1점"
date: 2026-12-19T09:00:00+09:00
category: models
sources:
  - name: "Meta — Muse Glimmer 1.5: Pushing the Frontier of Local Agentic Models"
    url: https://research.meta.ai/blog/muse-glimmer-1-5
    published: 2026-12-18T00:00:00+00:00
  - name: X (@alexandr_wang)
    url: https://x.com/alexandr_wang/status/2134033542409601057
  - name: The New Stack — Meta's Muse Glimmer 1.5 lets you run a Haiku-level coding model locally on your Mac
    url: https://thenewstack.io/meta-muse-glimmer-1-5-local/
    published: 2026-12-18T21:36:07+00:00
  - name: Let's Data Science — Meta releases Muse Glimmer 1.5, a 30B local agentic model
    url: https://letsdatascience.com/news/meta-releases-muse-glimmer-15-a-30b-local-agentic-model-cf18c54f
    published: 2026-12-18T00:00:00+00:00
tweet:
  author: Alexandr Wang
  handle: alexandr_wang
  text: "🚨 OPEN MODEL ALERT 🚨 1/ muse glimmer 1.5 is here as our next open model! same 30b architecture as glimmer 1.0, but with a massive leap in performance. it can take on bigger coding jobs and still run locally on a supported mac or a pc with a single consumer gpu. pic.twitter.com/6WOxDPBeVE"
  url: https://x.com/alexandr_wang/status/2134033542409601057
---

메타(Meta)가 12월 18일 공개한 오픈 웨이트 모델 '뮤즈 글리머 1.5(Muse Glimmer 1.5)'는 크기는 전작과 똑같은 300억 개 매개변수(30B)인데, 코딩 성적이 사실상 처음부터 다시 쓰였어요. 장시간 코딩 과제 벤치마크 DeepSWE v1.1에서 전작 글리머 1.0은 4.4점이었는데 1.5는 74.1점을 받았다고 메타는 밝혔어요. 메타의 알렉산드르 왕(Alexandr Wang)이 X에서 직접 알렸어요.

**'로컬 모델'이 뭐가 다른데?**

보통 쓰는 챗봇은 회사 데이터센터의 큰 모델에 인터넷으로 질문을 보내는 방식이에요. 로컬 모델은 내 컴퓨터에서 바로 돌아가 인터넷이 없어도 되고, 코드나 문서가 밖으로 나가지 않는다는 게 장점인데요. 대신 일반 PC 메모리에 들어갈 만큼 작아야 해서 성능이 한참 떨어지는 게 상식이었어요. 메타는 글리머 1.5가 "예전엔 수천억 개 매개변수가 있어야 가능했던 성능"을 낸다고 주장해요. 4비트로 줄인 버전(INT4·NVFP4) 두 가지를 함께 내놨고, 대화 기록을 담는 메모리도 4비트로 압축하면 32GB 램에 100만 토큰 문맥까지 들어간다고 해요. 메타가 잰 생성 속도는 RTX 5090에서 초당 271.8토큰, 애플 M5 맥스에서 55.6토큰(동시 사용자 1명 기준)이에요.

**경쟁 모델과 비교하면?**

메타 표에서 비슷한 크기 모델들과 견주면 차이가 커요. DeepSWE에서 알리바바의 큐원4-35B-A3B(63.0점)를 앞섰고, 터미널 작업 벤치마크 Terminal-Bench 4.1에선 34.9점으로 같은 모델(21.2점)보다 높았어요. 컴퓨터 화면 조작(OSWorld v2.1)도 32.1점으로 비교 대상 중 가장 높았어요. 다만 화면 속 요소 찾기(ScreenSpot Pro)는 인클링 2 미니가 앞섰고, 사실 지식을 묻는 AA-Omniscience는 큐원4(2.0점)가 글리머 1.5(-5.9점)보다 나았어요. 뉴스택은 이 모델을 클로드 하이쿠 5.5와 "견줄 만하다"고 소개했어요. 메타는 모델과 함께 내 컴퓨터에 서버를 띄워 기존 AI 앱을 연결하는 실행 도구 'muse-inference'도 공개했어요.

**어디까지 믿어도 돼?**

벤치마크 점수는 모두 메타가 직접 잰 것이고, 가장 높은 추론 설정(xhigh)에서 나온 값이에요. 지표 묶음인 아티피셜 어낼리시스 지수에서 34점을 받을 때 출력 토큰을 8,865만 개 썼는데, 전작은 3,950만 개로 6점이었어요. 설정이 달라 그대로 비교하긴 어렵다는 것. 속도도 사용자 한 명 기준이라 여럿이 함께 쓰는 환경은 다를 수 있어요.
