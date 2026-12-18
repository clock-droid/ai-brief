---
title: "싱킹머신즈 '잉클링 인터랙션' 공개…듣고 보며 동시에 일하는 음성 모델"
date: 2026-12-18T12:00:00+09:00
category: models
sources:
  - name: Thinking Machines Lab
    url: https://thinkingmachines.ai/news/inkling-interaction/
    published: 2026-12-17T19:46:15+00:00
  - name: X (@thinkymachines)
    url: https://x.com/thinkymachines/status/2133649998873292857
  - name: X (@johnschulman2)
    url: https://x.com/johnschulman2/status/2133652098701271254
  - name: Techmeme — Thinking Machines launches a free US preview of Inkling Interaction
    url: https://www.techmeme.com/261217/p64#a261217p64
    published: 2026-12-18T00:25:03+00:00
tweet:
  author: Thinking Machines
  handle: thinkymachines
  text: "An ideal collaborator understands your intent, however you choose to express it. Today, we are introducing our next step toward that ideal: Inkling Interaction. It perceives the world continuously, communicates judiciously, and takes action when needed. https://t.co/zbBCWC9TTM pic.twitter.com/hczwz6elim"
  url: https://x.com/thinkymachines/status/2133649998873292857
---

미라 무라티(Mira Murati)의 싱킹머신즈 랩(Thinking Machines Lab)이 12월 17일 실시간 음성·영상 모델 '잉클링 인터랙션(Inkling Interaction)'을 미국에서 무료 체험판으로 열었어요. 말을 듣고, 카메라·화면을 보고, 말하는 동안에도 도구를 부르고 뒤에서 다른 에이전트를 돌리는 모델이에요. 회사가 낸 표에서는 독립 평가 기관 아티피셜 어낼리시스(Artificial Analysis)의 음성-음성 지수가 86.9점으로, 비교한 모델 중 가장 높았어요.

**무엇이 다른 거야?**

지금까지 음성 비서는 대개 사람이 말을 끝내면 답하고, 검색 같은 일을 시키면 그동안 말을 멈췄어요. 싱킹머신즈는 5월 연구 미리보기 때부터 "주고받는 타이밍을 바깥 장치가 아니라 모델 안에 넣자"는 '인터랙션 모델'을 내세웠는데요. 이번 모델은 0.2초 단위로 듣기·보기·말하기를 이어 가면서, 일이 생기면 자기 복사본 같은 짧은 갈래(fork)를 떼어 도구 호출이나 긴 작업을 맡기고 결과가 오면 대화에 합쳐요. 회사는 이걸 "말뿐 아니라 행동까지 동시에 하는 것"이라고 설명했어요. 끼어들 때와 가만히 있을 때를 구분하도록 훈련했다는 점도 강조했어요. 시연에선 학생이 틀리면 바로 짚는 수학 과외와, 진료 중엔 조용히 기록만 하는 의료 비서가 나왔어요.

모델은 잉클링 2 계열로 전체 매개변수 약 4,100억 개 중 116억 개만 쓰는 구조예요. 예고판보다 오디오 토큰 속도를 절반(20Hz→10Hz)으로 줄였고, 두 사람이 동시에 말하는 학습 자료를 4배인 4,000억 토큰으로 늘렸다고 해요.

**어디까지 믿어도 돼?**

점수는 회사 발표 표 기준이고 일부는 회사가 직접 잰 값이에요. 음성 에이전트 시험 τ-보이스 2.0에선 혼자 78.9점으로 GPT-Live-1+아스트라(80.4)보다 낮았고, 뒤에 추론 모델을 붙여야 88.4점이 됐어요. 회사 스스로 의도가 분명해도 사용자가 말을 끝낼 때까지 도구 호출을 미루는 경향, 수십 단계 연쇄 작업에서 길을 잃는 문제, 흐릿한 글자를 지어내는 문제를 한계로 적었어요. 체험판은 만 18세 이상, 하루 15회·회당 6분으로 제한되고 개발자용 API는 일부 파트너에게만 열렸어요.
