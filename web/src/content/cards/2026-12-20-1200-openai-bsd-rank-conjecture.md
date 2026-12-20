---
title: "OpenAI \"BSD 추측 계수 부분 증명\"…밀레니엄 문제 주장"
date: 2026-12-20T12:00:00+09:00
category: science
post: 2026-11-25-1111-ai-math-breakthroughs-month
sources:
  - name: OpenAI 수학 저장소 — History (December 19, 2026)
    url: https://github.com/openai/math/blob/main/history.md#december-19-2026
    published: 2026-12-19T00:00:00+00:00
  - name: OpenAI — On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over ℚ (원고)
    url: https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf
    published: 2026-12-19T00:00:00+00:00
  - name: OpenAI 수학 저장소 — Lean 형식화 범위 안내 (묶음 386)
    url: https://github.com/openai/math/blob/main/lean/docs/386.md
  - name: X (@danintheory)
    url: https://x.com/danintheory/status/2134458685774876774
  - name: Scott Aaronson — Dispatches (댓글 #2)
    url: https://scottaaronson.blog/?p=10506
    published: 2026-12-20T00:15:00+00:00
  - name: NPR — AI solved one of math's hardest problems. Humanity learned nothing (so far)
    url: https://www.npr.org/2026/09/22/nx-s1-5968588/openai-navier-stokes-problem-mathematicians-learn-little
  - name: 위키백과 — Birch and Swinnerton-Dyer conjecture
    url: https://en.wikipedia.org/wiki/Birch_and_Swinnerton-Dyer_conjecture
tweet:
  author: Dan Roberts
  handle: danintheory
  text: "We made a millennial update to our math repo. https://t.co/L9PlM2pi8K"
  url: https://x.com/danintheory/status/2134458685774876774
---

OpenAI가 12월 19일 수학 저장소에 버치–스위너턴다이어(Birch and Swinnerton-Dyer, BSD) 추측의 '계수 부분'을 증명했다는 원고를 올렸어요. 클레이 수학연구소의 밀레니엄 문제 가운데 하나예요. 함께 올린 원고 3편까지 Lean 형식 증명이 붙었지만, 아직 외부 전문가 검토 전이라 "증명했다고 주장"하는 단계예요.

**BSD 추측이 뭐야?**

타원곡선은 y² = x³ + ax + b 꼴의 방정식인데요. 이 곡선 위의 유리수 좌표 점들은 덧셈 규칙이 있는 '군'을 이루고, 몇 개의 기본 점에서 나머지를 모두 만들어 낼 수 있어요. 그 독립적인 기본 점이 몇 개 필요한지가 '계수(rank)'예요. 1960년대 버치와 스위너턴다이어는 소수마다 곡선 위 점을 세어 본 수치 실험에서, 이 계수를 곡선의 L-함수가 s=1에서 몇 번 겹쳐 0이 되는지로 맞힐 수 있다는 걸 발견했어요. 점을 직접 찾는 대수의 질문을, 함수의 모양을 보는 해석의 질문으로 바꿔 답할 수 있다는 추측인 것.

**이번엔 뭐가 달라졌어?**

896쪽짜리 원고의 정리 1.1은 "유리수 위의 모든 타원곡선에서 계수는 L-함수가 s=1에서 0이 되는 차수와 같다"예요. 원고는 이것이 와일스(Andrew Wiles)가 쓴 밀레니엄 문제 공식 설명의 명제라고 밝혔어요. 같은 묶음의 다른 원고는 수체 위 모든 아벨 다양체의 샤–타파레비치 군(Tate–Shafarevich group)이 유한하다는 오랜 추측을 풀었다고 주장해요. 이 곡선들의 리만 가설, 양의 표수에서의 테이트 추측(인자)도 들어 있어요. OpenAI 연구자 댄 로버츠(Dan Roberts)는 X에 "수학 저장소에 '밀레니엄급' 업데이트를 했다"고만 적었어요. 12월 14일 빌 추측 때 "사소한(marginal) 업데이트"라고 했던 말장난을 이어 간 거예요.

**어디까지 믿어도 돼?**

OpenAI 스스로 선행 계수까지 맞추는 정밀 BSD 공식은 일반적으로 정하지 못했다고 적었어요. Lean 안내 문서에 따르면 계수 정리와 샤 군 유한성은 형식 증명이 있지만, 대칭 거듭제곱으로의 확장 등은 형식화 범위 밖이에요. OpenAI가 9월 나비에–스토크스 문제 원고를 냈을 때도 Lean 코드는 컴파일됐지만, 수학자들은 AI가 쓴 원고가 읽기 어려워 배운 게 별로 없다고 NPR에 말했어요. 스콧 애런슨(Scott Aaronson)은 블로그 댓글에서 "그럼 밀레니엄 문제는 셋 남았다"며 P 대 NP가 마지막이 될 거라고 했어요. 사람 정수론자의 평가와 외부 Lean 검사 결과는 아직 나오지 않았어요.
