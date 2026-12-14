---
title: "오픈AI '스카이다이브', 맥 화면 실시간으로 보며 조작…기존보다 17배 빨라"
date: 2026-12-15T06:00:00+09:00
category: agents
sources:
  - name: OpenAI — Meet Skydive
    url: https://openai.com/index/meet-skydive
    published: 2026-12-14T18:00:00+00:00
  - name: X (@gdb)
    url: https://x.com/gdb/status/2132558714838389209
  - name: The Deep View — OpenAI's Skydive shifts how we interact with AI
    url: https://www.thedeepview.com/articles/openai-s-skydive-shifts-how-we-interact-with-ai
  - name: The Decoder — OpenAI launches Skydive to let ChatGPT control computers via live video
    url: https://the-decoder.com/openai-launches-skydive-to-let-chatgpt-control-computers-via-live-video/
    published: 2026-12-14T20:08:32+00:00
  - name: AppleInsider — OpenAI is trying to make controlling your Mac as easy as on Star Trek
    url: https://appleinsider.com/articles/26/12/14/openai-is-trying-to-make-controlling-your-mac-as-easy-as-on-star-trek
  - name: Techmeme (블룸버그 올트먼 인터뷰 헤드라인)
    url: https://www.techmeme.com/261214/p46#a261214p46
    published: 2026-12-14T19:30:01+00:00
  - name: AI타임스 — 오픈AI, '스카이다이브' 공개...컴퓨터 제어 속도 최대 26배 높여
    url: https://www.aitimes.com/news/articleView.html?idxno=218444
    published: 2026-12-14T20:13:36+00:00
tweet:
  author: Greg Brockman
  handle: gdb
  text: "skydive is fast, realtime computer use. it feels like a human-first way of working with technology. one of the most delightful AI moments for many of our early testers, myself included. rolling out starting today! https://t.co/9aowmVgu8N"
  url: https://x.com/gdb/status/2132558714838389209
---

OpenAI가 12월 14일 맥용 챗GPT 앱에 '스카이다이브(Skydive)'를 내놨어요. 말하거나 글로 시키면 AI가 내 화면을 보면서 직접 클릭하고 타이핑하는 기능인데, 핵심은 속도예요. OpenAI는 화면을 보고 클릭하기까지의 반응 시간이 기존 챗GPT 컴퓨터 조작 기능보다 기본 설정에서 17배, 가장 빠른 설정에서 26배 빠르다고 밝혔어요.

**예전 방식과 뭐가 달라?**

지금까지 AI의 컴퓨터 조작은 '스크린숏 찍기 → 모델이 보고 판단 → 클릭 → 다시 스크린숏'을 되풀이하는 방식이었어요. 사진을 한 장씩 넘겨 보며 움직이는 셈이라 느릴 수밖에 없었던 것. 스카이다이브는 데스크톱 전체를 실시간 영상으로 모델에 흘려보내고, 사용자의 목소리도 '오디오 토큰'으로 바로 넣어요. 그래서 사용자가 요청을 다 말하기 전에 첫 단계를 시작하기도 한다고. 화면 위에 동그라미를 그리거나 글자를 띄워 "여기를 누르세요"처럼 사용법을 가르쳐 줄 수도 있어요.

실제 과제 기준으로는 차이가 줄어요. 데스크톱 소프트웨어 과제 모음인 OSWorld 2.1에서 정확도는 기존 기능과 비슷했고, 과제당 걸린 시간은 11분에서 약 2분으로 5배 넘게 줄었어요. 같은 과제에 사람은 중앙값 1.6시간이 걸린다고 OpenAI는 적었어요. 바탕 모델은 중간급 모델인 GPT-6.1 테라(Terra)인데요. 티보 소티오(Thibault Sottiaux) 책임자는 더 딥 뷰(The Deep View)에 이 모델이 시각·음성 이해와 속도·비용의 균형이 가장 맞는다며, 사용자가 모델을 고르게 할 계획은 없다고 말했어요.

**누가, 얼마나 쓸 수 있어?**

맥 앱에서 유럽경제지역·영국·스위스를 뺀 프로 요금제 사용자와 전 세계 비즈니스 프리미엄 사용자에게 먼저 열렸어요. 문제는 사용량이에요. 챗GPT·코덱스 한도를 함께 쓰는데, 듣고만 있어도 한도가 줄어요. 주간 한도를 몽땅 스카이다이브에 쓴다고 쳐도 월 100달러 프로 요금제는 주 5시간, 프로 500 요금제도 '가장 빠름' 설정에선 주 2.7시간이에요. 더 딥 뷰는 이 비용이 확산을 막는 가장 큰 걸림돌일 수 있다고 봤어요.

샘 올트먼(Sam Altman) CEO는 블룸버그 인터뷰에서 "시장에 이와 비슷한 느낌을 주는 건 없다"고 했다고 애플인사이더가 전했어요. 안전장치로는 AI가 하려는 말과 행동을 실시간으로 먼저 검사해 막고, 메시지 전송·파일 영구 삭제 전에는 몇 초 멈춰 확인을 받아요. 마우스를 움직이면 사용자 입력이 바로 우선해요. 화면 영상과 음성은 저장하지 않지만, 안전 검사에 걸리면 지시 기록과 화면의 글 요약, 행동 기록은 남길 수 있다는 단서가 붙어 있어요.
