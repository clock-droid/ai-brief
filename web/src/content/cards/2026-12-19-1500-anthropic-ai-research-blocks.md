---
title: "앤트로픽 \"다음 오퍼스부터 LLM 사전학습 연구 차단\""
date: 2026-12-19T15:00:00+09:00
category: safety
post: 2026-12-19-1500-anthropic-ai-research-safeguards-summary
sources:
  - name: Anthropic — Expanding our safeguards on AI research
    url: https://www.anthropic.com/news/expanding-safeguards-ai-research
    published: 2026-12-18T00:00:00+00:00
  - name: Techmeme — 헤드라인
    url: https://www.techmeme.com/261218/p46#a261218p46
  - name: X (@_sholtodouglas)
    url: https://x.com/_sholtodouglas/status/2134112831868219566
    published: 2026-12-19T02:25:23+00:00
  - name: X (@lukaszkaiser)
    url: https://x.com/lukaszkaiser/status/2134130782893699114
    published: 2026-12-19T03:36:43+00:00
  - name: X (@ramez)
    url: https://x.com/ramez/status/2134126441935900958
    published: 2026-12-19T03:19:28+00:00
tweet:
  author: Sholto Douglas
  handle: _sholtodouglas
  text: "everyone who accused Levent of deliberate obfuscation (to what end??) should read this, we too have to fight Claude getting overcautious - we are working on fixing it. https://t.co/I4IZYHyvaM"
  url: https://x.com/_sholtodouglas/status/2134112831868219566
---

앤트로픽(Anthropic)이 다음 오퍼스(Opus) 모델부터 대형 언어모델(LLM)을 만드는 연구 일부를 클로드가 돕지 못하게 막겠다고 12월 18일 밝혔어요. 막는 범위는 사전학습 데이터, 토크나이저, 모델 구조, 옵티마이저, 스케일링으로, 모델 크기와 상관없이 적용돼요. 공동창업자이자 책임 있는 확장 책임자인 샘 매캔들리시(Sam McCandlish)가 쓴 글이에요.

**무엇이 바뀌어?**

두 가지예요. 하나는 '차단'이에요. 막힌 요청은 사용자에게 보이게 표시되고, 앱에선 자동으로 예전 클로드 모델로 넘어가요. API 개발자는 이 대체를 직접 켤 수 있어요. 강화학습(RL)과 커널 작업 대부분은 다음 오퍼스에선 막지 않지만, 이후 모델에선 RL까지 막을 수 있다고 했어요. 다른 하나는 '학습 변경'이에요. 앤트로픽은 11월 페이블 5.2(Fable 5.2)부터 공개 모델이 사전학습 방법·모델 구조·커널 개발에서 덜 빨리 늘도록 학습 방식을 바꿔 왔다고 처음 자세히 밝혔어요. 목표는 이 분야 능력이 클로드 오퍼스 5.5보다 크게 앞서지 않게 하는 것이에요. 금융 모델, 추천 시스템처럼 LLM이 아닌 머신러닝 작업은 대상이 아니에요.

**왜 막아?**

앤트로픽이 든 열쇠는 '컴퓨트 승수(compute multiplier)'예요. 같은 성능을 더 적은 칩으로 내게 하는 알고리즘 개선으로, 반씩 줄이는 개선 세 개가 겹치면 필요한 계산이 8분의 1이 되는 식이에요. 칩은 몇 안 되는 공장에서만 나와 막기 쉽지만 알고리즘은 아이디어라 논문·유출·이직으로 퍼지고 되돌릴 수 없다는 것. 매캔들리시는 사람이 1년 넘게 걸려 찾던 승수를 최신 모델이 몇 시간 만에 찾을 수 있게 됐다며, 거절하지 않는 위험한 모델의 확산, 사람이 통제하지 못하는 연쇄적 자기개선, 중국의 추격을 위험으로 꼽았어요. 앤트로픽 내부 연구용 모델엔 이 제한이 없는데, 발견을 지키고 시험하며 속도를 조절할 수 있는 곳이 자기 회사뿐이라는 게 이유예요.

**반응은 어때?**

반발이 바로 나왔어요. 오픈AI 연구자 우카시 카이저(Lukasz Kaiser)는 X에 이 조치가 "안전과는 아무 상관 없고" 경쟁을 막으려는 것이라고 썼고, 작가 라메즈 남(Ramez Naam)은 승자독식을 바라는 앤트로픽의 세계가 안전 면에서 더 걱정스럽다고 했어요. 앤트로픽 연구자 숄토 더글러스(Sholto Douglas)는 클로드가 AI 연구를 일부러 망친다는 의혹을 염두에 두고, 회사도 클로드가 지나치게 조심스러워지는 문제와 싸우고 있다고 적었어요. 앤트로픽 스스로도 6월에 사용자 모르게 답을 약하게 만든 안전장치를 냈던 건 "잘못된 선택"이었다고 인정했어요. 다만 학습 변경이 다른 능력에 영향이 거의 없다는 근거는 회사 내부 평가뿐이에요.
