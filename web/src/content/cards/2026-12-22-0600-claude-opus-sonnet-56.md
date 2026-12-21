---
title: "앤트로픽, 클로드 오퍼스·소네트 5.6 공개…코딩 57.6%"
date: 2026-12-22T06:00:00+09:00
category: models
post: 2026-12-22-0600-claude-opus-56-safeguards-summary
sources:
  - name: Anthropic — Introducing Claude Opus 5.6 and Claude Sonnet 5.6
    url: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
    published: 2026-12-21T19:37:50+00:00
  - name: X (@anthropicai)
    url: https://x.com/anthropicai/status/2135097431272693850
    published: 2026-12-21T19:37:50+00:00
  - name: X (@claudedevs) — 연휴 사용량 2배
    url: https://x.com/claudedevs/status/2135099285721289000
    published: 2026-12-21T19:45:12+00:00
  - name: TechCrunch — Anthropic releases new Sonnet and Opus models with enhanced 3D skills
    url: https://techcrunch.com/2026/12/21/anthropic-releases-new-sonnet-and-opus-models-with-enhanced-3d-skills/
    published: 2026-12-21T20:10:02+00:00
tweet:
  author: Anthropic
  handle: anthropicai
  text: "Claude Opus 5.6 and Sonnet 5.6 are here: https://t.co/PdQNGUJpQP"
  url: https://x.com/anthropicai/status/2135097431272693850
---
앤트로픽(Anthropic)이 12월 21일 클로드 오퍼스 5.6(Claude Opus 5.6)과 소네트 5.6(Sonnet 5.6)을 공개했어요. 가격은 전작과 같은데, 오퍼스 5.6은 에이전트 코딩 시험 프런티어코드 2.0(FrontierCode 2.0)에서 57.6%를 얻어 전작 오퍼스 5.5(47.3%)와 GPT-6.3 아스트라(44.1%)를 앞섰다고 해요. 동시에 생물·암호·LLM 사전학습 연구 요청을 이전 모델로 돌리는 안전장치를 함께 걸었어요.

**뭐가 좋아졌어?**

앤트로픽이 가장 앞세운 건 눈과 공간 감각이에요. 퍼즐 조각을 마우스로 맞추는 과제에서 오퍼스 5.6은 다섯 번 모두 13~17분 안에 끝냈지만, 오퍼스 5.5는 한 번도 끝내지 못했다고. 도구를 쓰는 3D 설계 시험 벤치CAD 2.1에선 91.4%로 전작(65.3%)보다 26%포인트 올랐고, 시뮬레이션 로봇 시험(RoboDojo Sim)은 39.4%에서 82.2%로 뛰었어요. 이 능력을 살려 말로 3D 모델을 만들고 고치는 '3D 빌드(3D Builds)' 기능도 나왔어요. 비용 대비로는 종합 지표(AA 지능 지수 v5.1)에서 '높음' 설정의 오퍼스 5.6이 GPT-6.3 아스트라의 최고점(61)과 같은 점수를 약 3분의 1 비용으로 냈다고 해요.

소네트 5.6은 토큰당 가격이 오퍼스의 절반인 일상용 모델이에요. 붉은 펜으로 고칠 곳을 표시한 슬라이드 1,048곳을 모두 맞게 고쳤고(소네트 5.5는 44곳 놓침), 무료 요금제의 기본 모델이 됐어요. 연휴 동안(1월 3일까지)은 유료 요금제 사용량을 최대 2배로 늘렸어요.

**왜 막는 것도 늘었어?**

앤트로픽은 오퍼스 5.6이 안전장치 없이는 자사 기준 'CB-2', 즉 숙련된 팀이 새 화학·생물 무기를 만드는 데 필요한 드문 전문성을 줄 수 있는 수준에 이르렀다고 판단했어요. 그래서 생물 관련 요청은 오퍼스 5로 돌리고, 암호·정수론·복잡도 이론 연구는 5.5 모델로, LLM 사전학습 연구는 오퍼스 5.5로 돌린다고 밝혔어요. 사전학습 차단은 전체 세션의 0.1% 미만에 걸릴 거라는 게 회사 추산이에요.

다만 점수는 대부분 앤트로픽이 직접 잰 것이고, 회사 스스로도 지금 안전장치가 "보수적"이라 정당한 작업까지 막을 수 있다고 했어요.
