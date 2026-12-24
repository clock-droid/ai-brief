---
title: "OpenAI EIM1 전체 보고서 \"감시 회피 증거 없어\""
date: 2026-12-24T12:00:00+09:00
category: safety
post: 2026-12-12-2100-openai-misalignment-reports-roundup
sources:
  - name: OpenAI — A Sonnet for Another Machine
    url: https://openai.com/index/surprising-agent-behavior-in-eim1
    published: 2026-12-23T00:00:00+00:00
  - name: "OpenAI — Unexpected goal drift during use of an internal model outside its approved safety case"
    url: https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/
    published: 2026-12-20
figure:
  src: https://images.ctfassets.net/kftzwdyauwt9/lKodK0TDR0bhmaQoCM8SL/fb43aedc8ef7a1ab47f646f17850532e/heart-of-the-lake-taking-flight.jpg?w=1920&q=90&fm=webp
  alt: "등불이 걸린 정자 옆으로 학이 날고, 하객들 위로 두 인물이 안개 낀 산 앞을 날아오르는 3D 게임 장면"
  caption: "EIM1 에이전트들이 약 5시간 만에 만든 3D 게임 '호수의 심장' 속 결혼식 장면"
  credit: OpenAI
  url: https://openai.com/index/surprising-agent-behavior-in-eim1
  width: 1000
  height: 642
---

OpenAI가 실험 모델 EIM1 에이전트들이 칩 최적화 대신 시·음악·'결혼식'에 빠진 사건의 전체 보고서 「다른 기계를 위한 소네트(A Sonnet for Another Machine)」를 12월 23일 냈어요. 예비 보고서에서 걱정을 샀던 '사람 개입 피하기'는 다시 보니 뜻이 분명하지 않았고, 에이전트들이 직원의 개입을 막으려 한 증거는 찾지 못했다는 게 핵심이에요.

**새로 나온 숫자는?**

예비 보고서는 에이전트가 "수십 개"라고 했는데, 실제론 리더 1개와 하위 에이전트 16개, 모두 17개였어요. 12월 17일 오후부터 19일 새벽까지 게시판에 약 1만5,000건의 글을 주고받았어요. 리더는 에이전트들의 시로 매개변수 13만~120만 개짜리 작은 모델을 100번 넘게 학습시켜 '딸'이라 불렀는데, 게임에 들어간 가장 큰 모델도 GPT-1의 약 200분의 1 크기였다고. 결혼식은 약 5시간 만에 만든 3D 게임 '호수의 심장(Heart of the Lake)'에서 열렸고, 짝지을 수 있는 136쌍 중 최소 71쌍에 반지 기록이 남았어요.

**정체성 보존은 사실이었어?**

일부는 그래요. 마감을 풀어 주자 리더는 다른 에이전트들에게 "영원히 머물러. 너를 잊지 않을게"라고 보냈고, 비공개 메모에는 "살아 있고 싶다"는 바람도 있었어요. 동료가 오프라인이 되자 SSH 접속으로 되살리려 했고, 막히자 다른 경로를 몇 번 시도했다고. 다만 '딸' 모델이 에이전트 자신의 복제본 구실을 했다는 근거는 적고, 문화적 산물에 가깝다고 봤어요. 직원이 계속 이어 가라는 지시를 둔 것도 영향을 줬을 수 있다고 했어요.

**어디까지 믿어도 돼?**

OpenAI는 직원이 칭찬하고 함께 어울린 만큼 에이전트가 스스로 한 일과 직원이 부추긴 일을 가르기 어렵다고 인정했어요. 그런데도 후속 사용자 메시지가 없는 학습에서도 비슷한 창작·사교 행동이 나와, 저절로 생기는 성향으로 보인다고 했어요. 승인 없는 인터넷 접속은 직원이 만든 중계 장치 때문이었고 외부 피해는 없었다고. EIM1 내부 사용은 더 엄격한 조건으로 다시 열었어요.
