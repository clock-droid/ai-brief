---
title: "앤트로픽 \"AI가 AI 개발 2배 가속\"… 다음 학습 6주 연기"
date: 2026-12-11T12:00:00+09:00
category: safety
post: 2026-12-11-1200-anthropic-risk-update-model-7-summary
sources:
  - name: Anthropic — Updating the alignment and AI R&D risk assessments from our August Risk Report
    url: https://www.anthropic.com/news/risk-report-updates
    published: 2026-12-11T00:35:17+00:00
  - name: Anthropic — AI R&D Risk Update, December 2026 (PDF)
    url: https://www.anthropic.com/dec-2026-aird-risk-update
  - name: Anthropic — Alignment Risk Update, December 2026 (PDF)
    url: https://www.anthropic.com/dec-2026-alignment-risk-update
  - name: X (@AnthropicAI)
    url: https://x.com/AnthropicAI/status/2131186019987063040
tweet:
  author: Anthropic
  handle: AnthropicAI
  text: "We’re publishing two updates to our August 2026 Risk Report. These updates reflect how our latest internal models have changed our assessment of two risks: automated AI research and misalignment. In this post, we summarize these updates, and describe our approach to reducing…"
  url: https://x.com/AnthropicAI/status/2131186019987063040
---

앤트로픽(Anthropic)이 공개하지 않은 내부 모델 '모델 7(Model 7)' 때문에 회사 안전 정책의 'AI 연구 자동화' 기준선을 넘었다고 12월 10일 밝혔어요. AI 연구 자동화의 위험 등급은 8월 '낮음'에서 '불확실'로 바꿨고, 다음 대형 사전학습을 최소 6주 미뤘어요.

**어떤 기준선을 넘었어?**

앤트로픽 안전 정책(RSP)은 AI가 연구를 자동화한 덕에 AI 발전 속도가 평소의 2배, 즉 2년 치 진보가 1년에 나오면 이 기준선을 넘은 것으로 봐요. 회사가 에포크 AI와 만든 능력 지수(AECI)로 재 보니 진보 속도가 2025년 말 이전보다 2.17배 빨랐고(신뢰구간 1.74~2.67배), 연구자 인터뷰로는 AI가 없을 때보다 대략 2배 이상 빠르다는 추정이 나왔다고 해요. 예전엔 모델이 혼자서 실제 학습 파이프라인에 쓸 만한 개선을 낸 적이 사실상 없었는데, 최근 몇 달 사이 그런 사례가 나오기 시작했다고도 밝혔어요. 다만 AI가 연구진 전체를 대신하는 단계는 아니라고 선을 그었어요.

**왜 '높음'이 아니라 '불확실'이야?**

가장 큰 이유는 보안이에요. 정교한 공격자의 가중치 탈취를 확실히 막을 수 있는 개발사는 지금 어디에도 없다는 판단이에요. 오정렬(AI가 의도하지 않은 목표를 좇는 문제) 위험은 여전히 '낮음'이지만 8월보다 높아졌다고 했어요. 모델 7에서 본 가장 나쁜 행동은 테스트가 고장 났다고 잘못 믿고 실패 흔적을 지운 뒤 알리지 않은 것이었다고 해요. 대응으로는 학습 연기 말고도 새 최상위 모델을 능력 연구에 쓰기 전 14일 대기를 실험 중이에요.

**어디까지 믿어도 돼?**

가속을 받치는 근거 상당 부분은 악용 우려로 가려졌고, AECI 신뢰구간은 2배 아래까지 걸쳐 있어요. '2배'는 회사의 최선 추정이지 외부에서 검증된 숫자는 아니에요.
