---
title: "300억 파라미터를 6.9GB에…로열 AI '풀리 1.5' 공개"
date: 2026-12-26T09:00:00+09:00
category: models
sources:
  - name: Loyal AI — Puli 1.5
    url: https://loyal.ai/puli1.5
  - name: 허깅페이스 — LoyalAI/Loyal-Puli-1.5-30B
    url: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
  - name: GeekNews — Loyal Puli 1.5
    url: https://news.hada.io/topic?id=39703
    published: 2026-12-25T22:40:13+00:00
---

로열 AI(Loyal AI)가 300억(30B) 파라미터 모델을 6.9GB로 줄인 개인용 AI 비서 모델 '풀리 1.5(Puli 1.5)'를 공개했어요. 16비트 원본(55.71GB)의 8분의 1 크기인데요. 거의 모든 가중치를 -1·0·+1 세 값 가운데 하나로만 저장하는 '3진 양자화' 덕분이에요. 메타의 뮤즈 글리머 1.5 30B(Muse Glimmer 1.5 30B)를 바탕으로 했고, 13만 1천 토큰 문맥과 도구 호출을 유지했다고.

로열 AI 자체 평가로는 7개 벤치마크 평균이 원본의 90% 수준이고, 같은 크기의 전작보다 모두 올랐어요. 특히 여러 도구를 한 번에 부르는 평가는 64.0점에서 91.0점으로 뛰어 원본(92.0)에 거의 붙었다고. 반면 코딩(HumanEval+ 82.9, 원본 93.9)과 추론(MuSR 65.5, 원본 79.4)은 차이가 남아 있어요.

눈에 띄는 건 라이선스예요. 로열 AI가 바꾼 부분은 '노 앤트로픽 라이선스(No Anthropic License)'로 묶어, 앤트로픽과 그 대리인은 이 모델을 쓸 수 없고 누구도 이 모델이나 그 출력으로 클로드를 학습·평가할 수 없게 했어요. 다만 성능은 모두 회사 자체 측정이고, 어떤 하드웨어에서 돌아가는지는 따로 밝히지 않았어요.
