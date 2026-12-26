---
title: "텐센트 Hy4.1 플래시, 사무 과제 비용 딥시크의 8분의 1"
date: 2026-12-26T21:00:00+09:00
category: models
sources:
  - name: The Decoder
    url: https://the-decoder.com/tencent-claims-hy4-1-flash-nearly-matches-deepseek-on-office-work-for-far-less/
    published: 2026-12-26T09:48:43+00:00
  - name: GitHub — Tencent-Hunyuan/Hy4.1-flash
    url: https://github.com/Tencent-Hunyuan/Hy4.1-flash
  - name: OpenRouter — Hy4.1 flash
    url: https://openrouter.ai/tencent/hy4.1-flash
  - name: X (@TencentHunyuan)
    url: https://x.com/TencentHunyuan/status/2135963306020180200
    published: 2026-12-24T04:58:31+00:00
tweet:
  author: Tencent Hy
  handle: TencentHunyuan
  text: "⚡⚡⚡️Hy4.1 flash is here, a major upgrade over Hy4 flash! 👉Everyday productivity: Stronger at editing slides, working with documents, and handling spreadsheets. 🎦Frontend generation:​ Builds better frontends from a single prompt, especially SVGs, 2D animations, and… pic.twitter.com/KLWXi0aXTS"
  url: https://x.com/TencentHunyuan/status/2135963306020180200
---

24일 공개된 텐센트(Tencent)의 'Hy4.1 플래시'가 가중치를 공개한 모델이고, 사무 작업 성능은 딥시크(DeepSeek) 최신 경량 모델에 조금 못 미치지만 비용은 훨씬 싸다는 숫자가 나왔어요. 처음 공개 때는 트윗에 수치가 없었는데, The Decoder가 26일 텐센트 자료와 외부 순위표를 정리했어요.

텐센트 자체 사무 벤치마크 워크인덱스(WorkIndex) 2.0에서 Hy4.1 플래시는 딥시크 V4.1-플래시-1214와 텐센트 대표 모델 Hy4 바로 뒤였어요. 과제당 비용은 약 5센트로 딥시크 모델(40센트 가까이)의 8분의 1 수준이에요. 실제 사용자 과제로 매기는 에이전트 아레나(Agent Arena)에서는 82개 중 39위(딥시크 30위)였고 과제당 6센트 대 16센트였어요. 컴퓨터를 직접 조작하는 OSWorld 2.1에서는 과제의 74.9%를 해내 전작보다 6.8%p 올랐지만, 딥시크가 밝힌 83.3%에는 못 미쳤어요.

깃허브 설명으로는 전체 2,200억 개 매개변수 중 토큰마다 약 120억 개만 쓰고, 한 번에 100만 토큰까지 읽어요. 오픈라우터 가격은 입력 100만 토큰당 0.07달러, 출력 0.281달러로 전작과 같아요. 가중치는 허깅페이스에 '텐센트 Hy 라이선스'로 올렸는데, 아파치 2.0을 바탕으로 하되 대형 API 업체는 따로 허가를 받아야 해요. 다만 워크인덱스는 텐센트가 만든 시험이고, 텐센트도 여러 앱을 오가는 과제는 아직 약하다고 인정했어요.
