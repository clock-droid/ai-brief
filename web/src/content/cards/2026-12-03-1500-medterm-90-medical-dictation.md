---
title: "의사 받아쓰기 AI 7종, 1위도 의학 용어 17% 놓쳐"
date: 2026-12-03T15:00:00+09:00
category: medicine
sources:
  - name: X (@kaggle)
    url: https://x.com/kaggle/status/2128247897154035926
    published: 2026-12-02T22:00:14+00:00
  - name: Appen — MedTerm-90 Medical Speech-to-Text Benchmark
    url: https://www.appen.com/research/medterm-90-medical-speech-to-text-benchmark
tweet:
  author: Kaggle
  handle: kaggle
  text: "Today, in collaboration with @AppenResearch , we are launching MedTerm-90, a benchmark that tests whether AI can accurately transcribe physician dictation recordings without missing critical clinical terminology. It evaluates frontier multimodal and dedicated speech-to-text… pic.twitter.com/PnlmuwhRVk"
  url: https://x.com/kaggle/status/2128247897154035926
---

의사의 구술 녹음을 글로 옮기는 AI 7종을 실제 진료 녹음으로 견줘 보니, 1위 모델도 의학 용어 여섯 개 중 하나꼴로 놓쳤어요. 데이터 회사 아펜(Appen)과 캐글(Kaggle)이 12월 2일 공개한 'MedTerm-90' 벤치마크 결과예요. 1위는 일레븐랩스(ElevenLabs) 스크라이브 v2로 의학 용어 재현율 83.35%, 이어 OpenAI gpt-transcribe 81.79%, 마이크로소프트 MAI-Transcribe 2 81.31%, 구글 제미나이 3.5 트랜스크라이브 80.65%였어요. 2~4위는 신뢰구간이 겹쳐 사실상 동률이고, xAI 그록 STT 1.0은 66.74%로 가장 낮았어요.

**왜 '단어 오류율'이 아니라 '용어'를 봤어?**

예전 음성 인식 평가는 전체 단어 중 몇 개를 틀렸는지(단어 오류율)를 셌는데요. 이 방식으론 "95% 정확한" 받아쓰기도 정작 중요한 약 이름 하나, 혈압 수치 하나를 빠뜨릴 수 있어요. 그래서 아펜은 14개 진료과 의사 1,413건, 90.5시간의 실제 구술 녹음에서 의료진이 검증한 의학 용어 3만 17개가 살아남았는지만 셌어요. "126/62"와 "126 over 62"처럼 같은 뜻이면 인정하고, 철자가 비슷해도 다른 약이 되면 틀린 것으로 봤어요. 녹음의 70%는 압축된 전화 구술 음성이고, 테스트한 회사들에 팔린 적 없는 데이터만 썼다고 해요.

**틀리면 얼마나 위험해?**

아펜은 비슷하게 틀린 표기 6,425건을 임상 위험도로 나눠, 191건은 잠재적으로 치명적, 1,027건은 심각하다고 분류했어요. 7개 모델 모두 저나트륨혈증(hyponatremia)을 정반대 상태인 고나트륨혈증으로 적었고, 진통소염제 토라돌(Toradol)을 마약성 진통제 트라마돌로 바꾼 모델도 있었다고. 어느 모델도 85% 재현율에 못 미친 녹음이 전체의 28%였어요.

다만 아펜은 AI 학습 데이터를 파는 회사이고, 평가 데이터와 채점 기준도 아펜의 것이에요. 방법과 한계를 담은 전체 보고서는 신청해야 받을 수 있어 확인하지 못했어요.
