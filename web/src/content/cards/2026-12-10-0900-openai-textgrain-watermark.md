---
title: "OpenAI 글 워터마크, 단어 20% 지우면 탐지율 47%"
date: 2026-12-10T09:00:00+09:00
category: safety
sources:
  - name: The Decoder — OpenAI's ChatGPT text watermark is too unreliable for everyday use
    url: https://the-decoder.com/openais-chatgpt-text-watermark-is-too-unreliable-for-everyday-use/
    published: 2026-12-09T20:27:00+00:00
---

OpenAI가 챗GPT 글에 심는 워터마크 기술 '텍스트그레인(textGrain)'의 확장 연구를 공개했는데, 독일 AI 매체 더 디코더(The Decoder)는 수치를 보면 일상적으로 AI 글을 가려내기엔 아직 못 미더운 수준이라고 짚었어요.

글 워터마크는 모델이 다음 단어를 고를 때 눈에 띄지 않는 통계적 치우침을 심어 두고, 나중에 그 치우침으로 AI가 쓴 글인지 확인하는 방식이에요. 연구에 따르면 손대지 않은 GPT-5.4 글에선 약 90%를 잡아냈어요. 하지만 단어 20%를 무작위로 지우면 탐지율이 47.26%로 떨어졌고, 단어 약 6%를 동의어로 바꾸면 80.37%였어요. 같은 조건에서 구글 딥마인드의 신스ID-텍스트(SynthID-Text)는 43.45%, 텍스트실(TextSeal)은 38.78%로 더 낮았어요.

연구진은 워터마크가 단어 선택을 얼마나 세게 묶을지 조절할 수 있고, 시험한 과제에서는 워터마크를 넣은 답의 품질이 넣지 않은 답과 비슷했다고 밝혔어요. 코드는 아파치 2.0 라이선스로 공개됐어요. 더 디코더에 따르면 OpenAI는 이 워터마크를 EU에서만 챗GPT 글에 의무로 넣고 있어요. 다만 무작위로 단어를 지우는 실험은 사람이 실제로 글을 고치는 방식과 다르다는 점도 함께 짚었어요.
