---
title: "게임 AI 루민 2, 사이버펑크 본편 23.7시간에 끝까지"
date: 2026-12-02T21:00:00+09:00
category: agents
sources:
  - name: X (@WeihaoTan64)
    url: https://x.com/WeihaoTan64/status/2127980313880223900
    published: 2026-12-02T04:16:57+00:00
  - name: "arXiv — Lumine 2: An Open Generalist Agent for Completing Full-Length AAA Games"
    url: https://arxiv.org/abs/2612.02332
    published: 2026-12-01T18:01:24+00:00
  - name: 허깅페이스 — LumineResearch/Lumine2 모델 카드
    url: https://huggingface.co/LumineResearch/Lumine2
    published: 2026-12-01T18:00:00+00:00
tweet:
  author: Weihao Tan
  handle: WeihaoTan64
  text: "Introducing Lumine 2: the first generalist agent to complete full-length AAA games. Pixels in, keyboard + mouse out, in real time. ✅ Cyberpunk 2077 in 23.7h ✅ Spider-Man 2 in ~23h ✅ Phantom Liberty, never seen in training ✅ WoW, Genshin & more 🔥👉 https://t.co/e3cy0R6ttj pic.twitter.com/3gqSCJu9H2"
  url: https://x.com/WeihaoTan64/status/2127980313880223900
---

화면만 보고 키보드·마우스로 대형 게임의 메인 스토리를 끝까지 깬 AI가 나왔다고 연구진이 주장했어요. 웨이하오 탄(Weihao Tan) 등 17명이 12월 1일 공개한 '루민 2(Lumine 2)'는 「사이버펑크 2077」 본편을 23.7시간, 「마블 스파이더맨 2」를 약 23시간에 혼자 끝냈다고 해요. 연구진은 사이버펑크 기록이 평균적인 사람 플레이어보다 빠르다고 밝혔어요.

**뭐가 어려운 일이었어?**

게임 AI는 예전에도 있었지만 대개 바둑이나 스타크래프트처럼 게임 내부 정보를 직접 받거나 한 게임만 파고들었어요. 루민 2는 사람처럼 화면(초당 5장)을 보고, 0.2초마다 키보드·마우스 입력을 하나씩 내요. 수십 시간짜리 게임을 하려면 방금 본 것과 몇 분 전 결정한 것을 함께 기억해야 하는데요. 최근 24초 화면과, 생각을 거친 순간을 최대 15개까지 '에피소드'로 따로 남기는 두 겹의 기억으로 이 문제를 풀었다고. 134개 게임, 1만 시간 넘는 플레이로 학습했어요.

눈여겨볼 건 일반화예요. 학습에 없던 확장팩 「팬텀 리버티」의 메인 스토리도 끝냈고, 평가한 35개 게임 중 처음 보는 14개에서도 몇 시간씩 진척을 냈다고 해요. 알리바바의 공개 모델 큐웬 3.5(Qwen3.5-9B)를 바탕으로 했고, 게임과 함께 RTX 5090 그래픽카드 한 장에서 실시간으로 돌아가요. 가중치는 아파치 2.0으로 공개했어요.

**어디까지 믿어도 돼?**

모두 연구진 자체 측정이고 동료 검토 전이에요. 연구진은 이제 세밀한 조작보다 여러 감각을 묶는 기억이 반복되는 실패 원인이라고 분석했어요. 키 입력이 게임 창 밖으로도 나가므로 개인 정보가 없는 별도 컴퓨터에서 지켜보며 돌리고, 온라인 게임 부정행위에는 쓰지 말라고 당부했어요.
