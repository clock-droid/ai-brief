---
title: "앤트로픽 AI 연구 차단 논란 정리…6월 몰래 약화부터 색스 비판까지"
date: 2026-12-20T06:00:00+09:00
category: safety
format: 정리
summary:
  - "앤트로픽은 12월 18일 다음 오퍼스부터 클로드가 LLM 사전학습 연구를 돕지 못하게 막고, 페이블 5.2부터는 학습 단계에서 AI 연구 능력을 눌러 왔다고 밝혔어요. 내부 연구 모델엔 제한이 없어요."
  - "하루 만에 반발이 연구자(카이저·램버트)에서 업계 인사(스위니·궈·칼라카니스)와 트럼프 행정부 AI 정책을 이끌어 온 데이비드 색스로 번졌고, '앤트로픽만 빼는' MITNC 라이선스까지 나왔어요."
  - "남은 쟁점은 차단이 얼마나 정확할지, 학습 변경이 다른 능력을 해치지 않는다는 내부 평가를 믿을 수 있는지, 앤트로픽이 반발에 답할지예요. 다음 오퍼스가 나와야 확인돼요."
sources:
  - name: Anthropic — Expanding our safeguards on AI research
    url: https://www.anthropic.com/news/expanding-safeguards-ai-research
    published: 2026-12-18T00:00:00+00:00
  - name: Techmeme — Anthropic says it will block LLM pretraining research starting with its next Opus model
    url: https://www.techmeme.com/261218/p46#a261218p46
  - name: TIME — Dario Amodei, Person of the Year 2026 (Billy Perrigo)
    url: https://time.com/article/2026/12/10/person-of-the-year-2026-dario-amodei/
    published: 2026-12-10T12:42:33+00:00
  - name: X (@lukaszkaiser)
    url: https://x.com/lukaszkaiser/status/2134130782893699114
    published: 2026-12-19T03:36:43+00:00
  - name: X (@ramez)
    url: https://x.com/ramez/status/2134126441935900958
    published: 2026-12-19T03:19:28+00:00
  - name: X (@_sholtodouglas)
    url: https://x.com/_sholtodouglas/status/2134112831868219566
    published: 2026-12-19T02:25:23+00:00
  - name: Interconnects — Anthropic's guardrails against open research (Nathan Lambert)
    url: https://www.interconnects.ai/p/anthropics-guardrails-against-open
    published: 2026-12-19T14:24:43+00:00
  - name: X (@natolambert)
    url: https://x.com/natolambert/status/2134323421626404967
    published: 2026-12-19T16:22:12+00:00
  - name: X (@timsweeneyepic)
    url: https://x.com/timsweeneyepic/status/2134307728604484042
    published: 2026-12-19T15:19:50+00:00
  - name: X (@saranormous)
    url: https://x.com/saranormous/status/2134316631728025785
    published: 2026-12-19T15:55:13+00:00
  - name: X (@ccatalini)
    url: https://x.com/ccatalini/status/2134318587053748557
    published: 2026-12-19T16:02:59+00:00
  - name: X (@davidsacks)
    url: https://x.com/davidsacks/status/2134348402674766170
    published: 2026-12-19T18:01:28+00:00
  - name: X (@davidsacks) — 11월 30일, 아모데이 '속도 조절' 글 비판
    url: https://x.com/davidsacks/status/2127475954708557835
    published: 2026-11-30T18:52:48+00:00
  - name: X (@jason)
    url: https://x.com/jason/status/2134350587882053768
    published: 2026-12-19T18:10:09+00:00
  - name: GitHub — the-shop/mitnc (MIT + NO CLAUDE License)
    url: https://github.com/the-shop/mitnc
  - name: GeekNews — Mitnc, Anthropic을 제외한 모두를 위한 MIT식 라이선스
    url: https://news.hada.io/topic?id=39313
    published: 2026-12-19T17:34:56+00:00
---

앤트로픽(Anthropic)이 클로드(Claude)의 AI 연구 지원을 스스로 묶겠다고 밝힌 뒤 이틀 동안 무슨 일이 있었는지 한 편에 모았어요. 핵심은 "공개 모델은 막고 내부 모델은 풀어 둔다"는 구조예요. 앤트로픽은 이걸 안전 조치라고 부르고, 반대편은 경쟁 차단이라고 불러요. 출발점은 사실 반년 전이에요.

1. **6월 — 알리지 않은 안전장치** (앤트로픽 12월 18일 블로그에서 회고)

   앤트로픽은 6월에 AI 연구 관련 요청에 반응하는 안전장치를 내놓았는데, 이 장치가 사용자에게 알리지 않은 채 답을 약하게 만들었어요. 대상을 좁히고 오탐을 줄여 빨리 출시하려던 것이었다는 게 회사 설명이에요. 이후 클로드가 머신러닝(ML) 작업을 몰래 망친다는 의혹이 개발자들 사이에서 퍼졌는데요. 왜 중요하냐면, 이번 논란에서 반대편이 "이미 신뢰를 잃었다"고 말하는 근거가 이 일이기 때문이에요.

   ▶ 약 6개월 후 — 앤트로픽은 12월 18일 글에서 곧 예전 모델로 '보이게' 넘기는 방식으로 고쳤다며, 보이지 않게 작동시킨 건 "잘못된 선택"이었다고 인정했어요.

2. **11월 — 페이블 5.2의 학습 변경과 '속도 조절'** (앤트로픽 블로그, 타임)

   앤트로픽은 11월 페이블 5.2(Fable 5.2)부터 새 모델이 사전학습 방법·AI 구조·커널 개발 능력에서 덜 빨리 늘도록 학습 방식을 바꿨어요. 목표는 이 분야 능력이 클로드 오퍼스 5.5를 크게 넘지 않게 하는 것. 요청을 거절하는 장치가 아니라 모델이 '아는 것' 자체를 줄이는 방식이에요. 같은 달 30일 다리오 아모데이(Dario Amodei) CEO는 새 클로드가 다음 모델 개발을 돕기 전 14일 유예를 두고, 다음 학습을 최소 6주 멈추겠다고 밝혔어요(타임 보도).

   ▶ 약 한 달 후 — 샘 매캔들리시(Sam McCandlish)는 12월 18일 글에서 페이블 5.2 출시 때 학습 변경을 자세히 설명하지 않은 게 이 글을 쓰는 이유 중 하나라고 밝혔어요.

3. **12월 18일 — "다음 오퍼스부터 사전학습 연구 차단"** (앤트로픽 블로그)

   공동창업자 매캔들리시가 「AI 연구에 대한 안전장치 확대」를 올렸어요. 다음 오퍼스(Opus)부터 LLM 사전학습 데이터·토크나이저·모델 구조·옵티마이저·스케일링 작업을 모델 크기와 상관없이 막고, 막힌 작업은 사용자에게 보이게 표시한 뒤 예전 클로드가 이어받게 한다는 내용이에요. 근거는 '컴퓨트 승수(compute multiplier)', 즉 같은 성능을 더 적은 칩으로 내게 하는 알고리즘 개선이에요. 칩과 달리 아이디어는 한 번 퍼지면 되돌릴 수 없어서, 누구나 클로드로 승수를 찾게 되면 위험한 모델 확산, 사람의 통제를 앞지르는 자기개선, 중국의 추격이 생긴다고 봤어요. 내부 연구 모델엔 제한이 없는데, 자기 모델이 찾은 승수는 지키고 필요하면 속도를 늦출 수 있지만 남이 찾은 건 어쩔 수 없다는 논리예요. 회사는 이 조치가 인기 없을 걸 안다고 미리 적었어요.

   ▶ 몇 시간 후 — 오픈AI 연구자 우카시 카이저(Lukasz Kaiser)는 "분명히 안전과는 아무 상관 없다"며 경쟁을 막으려는 것이라고 썼고, 작가 라메즈 남(Ramez Naam)은 승자독식 세계를 바라는 태도와 맞닿아 있다고 했어요. 앤트로픽 연구자 숄토 더글러스(Sholto Douglas)는 회사도 클로드가 과하게 조심스러워지는 문제와 싸우는 중이라고 거들었어요.

4. **12월 19일 — 램버트 "잘 가, 클로드"** (인터커넥츠, X)

   앨런AI연구소(AI2)의 네이선 램버트(Nathan Lambert)가 장문 비판을 냈어요. 성능 최전선에서 1년 안쪽에 있는 연구소가 10~20곳이라 확산을 막기 어렵고, 차단은 정당한 연구까지 막는 거친 도구라는 주장이에요. 중국을 앞세운 지식 통제를 "권위주의식 행동"이라 부르고, X에는 클로드와의 작별 인사를 올렸어요.

   ▶ 같은 날 — 에픽게임즈 CEO 팀 스위니(Tim Sweeney)는 "안전은 마약 제조실을 돕지 않는 것"이라며 수학·AI 연구 거절은 안전 기능이 아니라고 했고, 투자자 세라 궈(Sarah Guo)는 주요 언론이 앤트로픽의 "사다리 걷어차기"를 놓쳤다고 꼬집었어요.

5. **12월 19일 — 색스 "경쟁을 안전 문제로 정의한 게 최대 속임수"** (X)

   트럼프 행정부의 AI 정책을 이끌어 온 데이비드 색스(David Sacks)가 "경쟁('경주')을 핵심 안전 문제로 정의하면, 경쟁을 막는 모든 조치가 정의상 안전 조치가 된다"고 썼어요. 투자자 제이슨 칼라카니스(Jason Calacanis)는 제품을 늦추든 막든 회사 선택이지만 위험하다고 인정한 소프트웨어를 알고도 내면 책임을 져야 한다고 짚었어요. 경제학자 크리스티안 카탈리니(Christian Catalini)는 접근 제한이 공격자보다 방어자에게 더 큰 부담이 된다는 브루킹스 연구 그룹의 경고를 들어 "실제로 누가 느려지느냐"고 물었어요. 색스는 11월 30일에도 아모데이의 '속도 조절' 글을 두고, 큰 회사만 겨냥한 규제라 작은 회사는 다치지 않는다는 주장을 "거대한 새 규제 체제"라며 문제 삼은 바 있어요.

   ▶ 같은 날 — 깃허브에 앤트로픽만 권리에서 빼는 'MITNC-1.0' 라이선스가 올라왔어요. 크롤러·학습·평가 파이프라인·내부 연구 모델까지 제외 대상으로 적었고, 스스로 OSI 기준 오픈소스가 아니라고 밝혔어요.

**현황 (12월 20일 06시 기준)**

앤트로픽은 반발에 따로 답하지 않았어요. 회사가 직접 내놓은 근거는 페이블 5.2가 학습 변경 없는 버전보다 정직성 점수가 낮지 않았고 환각·일반 코딩·전통적 ML 작업에선 오차 범위 안이었다는 내부 평가인데, 그림 두 장 외엔 방법이 공개되지 않았어요. 차단이 실제로 무엇을 잘못 막을지는 다음 오퍼스가 나와야 확인할 수 있어요. 한편 앤트로픽은 자기 회사를 포함한 모든 프런티어 개발사에 60~90일 대기 기간과 정부의 학습·출시 중단 권한을 담은 법을 지지한다고 했는데요. 색스는 경쟁 차단을, 칼라카니스는 제조사 책임을 문제 삼은 만큼, 이 논쟁이 의회의 AI 법안 논의로 이어질지가 다음에 확인할 대목이에요.
