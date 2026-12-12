---
title: "코덱스 지속 모드, '쉬는 동안엔 토큰 0'…대신 한도 빨리 찬다"
date: 2026-12-13T06:00:00+09:00
category: agents
post: 2026-12-12-0600-gpt-6-3-astra-summary
sources:
  - name: ChatGPT 도움말 — Long-running work (Persistent mode)
    url: https://learn.chatgpt.com/docs/long-running-work?surface=app
  - name: The Decoder — OpenAI details Codex's Persistent Mode for keeping GPT-6.3 Astra working without repeated prompts
    url: https://the-decoder.com/openai-details-codexs-persistent-mode-for-keeping-gpt-6-3-astra-working-without-repeated-prompts/
    published: 2026-12-12T18:41:18+00:00
---

OpenAI가 GPT-6.3 아스트라와 함께 내놓은 코덱스(Codex)의 '지속 모드(Persistent mode)' 사용법 문서를 공개했어요. 출시 때는 "하루 넘게 혼자 일한다"는 설명뿐이었는데요. 이번 문서로 실제로는 일하다 멈춰 기다리고, 다시 깨어나 확인하는 방식이라는 게 드러났어요. 문서는 "앱에 '쉬는 중(Resting)'이 뜨면 코덱스는 확인 사이에 기다리는 중이고 모델 토큰을 쓰지 않는다"고 설명해요.

기본값은 꺼져 있어요. 챗GPT 데스크톱 앱 설정에서 켜면 모델 선택 창에 무한대(∞) 버튼이 생기고, 아스트라를 고른 뒤 원하는 결과를 적어 보내면 돼요. 예시로는 리액트 네이티브 앱을 안드로이드(코틀린)·iOS(스위프트) 앱으로 기능 하나씩 옮기기, 3D 렌더를 보고 조명·형태를 고쳐 다시 렌더하기, 문서에 달린 댓글을 확인해 고치고 답하기를 들었어요. 그 대가도 적었어요. 같은 나비에–스토크스 증명 애니메이션 요청이 '울트라' 모드로는 약 7분, 지속 모드로는 약 25분 걸렸고, 어떤 작업은 토큰을 훨씬 많이 써서 사용 한도에 더 빨리 닿을 수 있다고 해요.

다만 쉬는 시간과 일하는 시간이 실제로 어떻게 나뉘는지, 하루짜리 작업에 토큰이 얼마나 드는지 수치는 공개하지 않았어요.
