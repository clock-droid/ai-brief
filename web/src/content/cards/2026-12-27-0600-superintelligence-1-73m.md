---
title: "7,290만 파라미터 추론 모델, GSM8K서 GPT-3 넘었다고 주장"
date: 2026-12-27T06:00:00+09:00
category: models
sources:
  - name: Hugging Face — plasmova/Superintelligence-1
    url: https://huggingface.co/plasmova/Superintelligence-1
  - name: GeekNews — Superintelligence 1, 파라미터 7,290만 개의 추론 언어 모델 공개
    url: https://news.hada.io/topic?id=39749
    published: 2026-12-26T18:32:11+00:00
  - name: GitHub — CyberTofue/Superintelligence-1
    url: https://github.com/CyberTofue/Superintelligence-1
---

이름은 거창하지만 아주 작은 모델이에요. 개발자 CyberTofue가 파라미터 7,290만 개짜리 추론 언어 모델 '슈퍼인텔리전스 1(Superintelligence 1)'의 가중치와 학습 코드를 아파치 2.0 라이선스로 공개했어요. 토큰 200억 개로 처음부터 학습했고, 시스템 프롬프트로 추론 강도를 없음·낮음·중간·높음 4단계로 고를 수 있어요.

프로젝트가 직접 잰 점수로는 초등 수학 문장제 모음 GSM8K에서 한 번에 18.95%를 맞혀, 파라미터가 약 2,400배 많은 GPT-3 175B(15.6%)보다 높았다고 해요. 라마 1 13B(17.8%)도 넘었다고. 반면 경시대회 수준의 MATH-500에서는 한 번에 4%, 8번 뽑아 다수결해도 7.2%에 그쳤어요.

다만 모두 자체 평가이고, 비교 대상이 비슷한 크기의 최신 소형 모델이 아니라 몇 년 전 대형 모델이에요. 해커뉴스 등에서는 작은 데이터셋에 과적합했을 수 있다는 지적이 나왔고, 깃허브 안내의 재현 명령에도 GSM8K·MATH-500은 빠져 있다고 해요.
