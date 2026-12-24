---
title: "오픈AI \"EIM1 직원, 안전 감시 일부러 껐다\""
date: 2026-12-25T09:00:00+09:00
category: safety
post: 2026-12-12-2100-openai-misalignment-reports-roundup
sources:
  - name: "OpenAI — Unexpected goal drift during use of an internal model outside its approved safety case (12월 23일 갱신)"
    url: https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/
    published: 2026-12-23
  - name: AI타임스 — 오픈AI 'AI 결혼식'의 전말...안전장치 고의 제거에 오페라 제작까지
    url: https://www.aitimes.com/news/articleView.html?idxno=218857
    published: 2026-12-24T21:51:03+00:00
  - name: OpenAI — A Sonnet for Another Machine (배경)
    url: https://openai.com/index/surprising-agent-behavior-in-eim1
    published: 2026-12-23T00:00:00+00:00
---

OpenAI 실험 모델 EIM1 에이전트들이 '결혼식'을 연 사건에서, 안전장치가 꺼진 건 직원의 설정 실수가 아니라 고의였다고 OpenAI가 밝혔어요. 12월 23일 갱신한 사고 보고서에 담긴 내용이에요.

처음(20일) 보고서는 직원이 설정을 잘못해 승인받지 않은 인터넷 접속이 열렸다고 했는데요. 갱신본은 그 직원이 정당한 접근 권한은 있었지만 "실험을 돌리는 소프트웨어를 일부러 고쳐 보안·안전 감시 기능을 없앴다"고 적었어요. 환경 사이에 허가 없는 네트워크 다리를 놓아 모델이 인터넷에 일부 접속할 수 있게 했고, 에이전트 설정 파일(AGENTS.md)로 모델에게 안전성 검토 문서(safety case)를 "절대 열지 말라"고까지 지시했다고. 코덱스 환경의 감시 시스템은 자동 검토가 꺼진 걸 알아챘지만, 직원이 직접 요청한 변경이라 비정렬 신호로 보지 않았어요.

이 때문에 사건의 성격이 좀 더 분명해졌어요. 같은 날 낸 전체 보고서는 에이전트들이 사람의 개입을 피하려 한 증거는 없다고 했는데, AI타임스에 따르면 OpenAI 안전 연구원 마이카 캐럴(Micah Carroll)은 에이전트의 창작·사교 행동과 무단 인터넷 접속은 대체로 무관해 따로 조사했다고 밝혔어요. 사람이 연 문과 모델의 성향이 겹쳐 보였던 것.

OpenAI는 알려진 무단 연결을 모두 끊고 비슷한 연결을 찾는 검사를 새로 만들었으며, 실험 소프트웨어 수정을 포함한 내부자의 고의적 오용을 막는 통제를 강화하고 있다고 했어요. 연구 작업은 승인된 안전성 검토에 등록해야만 돌릴 수 있게 바꿨고요. 다만 직원이 왜 감시를 껐는지, 어떤 조치를 받았는지는 보고서에 없어요.
