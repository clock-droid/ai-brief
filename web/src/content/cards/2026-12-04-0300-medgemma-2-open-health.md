---
title: "구글 메드젬마 2 공개…진료기록 조회·임상 계산 '에이전트'로"
date: 2026-12-04T03:00:00+09:00
category: medicine
sources:
  - name: Google Research — Introducing MedGemma 2
    url: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/
    published: 2026-12-03T17:11:45+00:00
figure:
  src: https://storage.googleapis.com/gweb-research2023-media/images/MedGemma2Figure2-BenchmarkComparison.width-1250.png
  alt: "MedGemma 2와 Gemma 4를 E4B·26B 크기별로 네 가지 임상 벤치마크에서 비교한 막대그래프"
  caption: "임상 도구 사용·전자의무기록 벤치마크 4종 점수. 두 크기 모두 메드젬마 2(파랑)가 기반 모델 젬마 4(회색)보다 높음"
  credit: Google Research
  url: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/
  width: 1250
  height: 864
---

구글이 12월 3일 의료용 공개 모델 메드젬마 2(MedGemma 2)를 내놨어요. 질문에 답만 하던 1세대와 달리, 이번엔 진료기록을 직접 조회하고 계산 코드를 짜서 돌리는 '에이전트'로 쓰게 만든 게 핵심이에요.

**뭐가 달라졌어?**

메드젬마는 구글의 공개 모델 젬마(Gemma)를 의료 데이터로 추가 학습시킨 모델이에요. 2025년 1세대는 1,000만 번 넘게 내려받혔고 파생 모델이 1,000개를 넘었다고. 이번 2세대는 젬마 4 기반으로 두 크기가 나왔어요. 총 260억 개 중 40억 개만 쓰는 전문가 혼합 모델(26B MoE)은 80GB급 GPU 한 장으로 병원 서버에서 돌리고, 작은 E4B는 압축하면 4~5GB라 휴대폰에서도 돌아가요.

새 기능은 도구 호출이에요. 전자의무기록 표준(FHIR)이나 SQL 질의를 써서 환자 기록을 찾고, 신장 기능 같은 임상 수치를 계산할 땐 파이썬 코드를 짜서 격리된 환경에서 실행하고, 답에는 근거 문서 구절을 붙여요. 사람이 계산기를 두드리듯 모델이 계산을 코드에 맡기는 방식인 것.

**성능은 얼마나 늘었어?**

비교 대상은 기반 모델 젬마 4예요. 임상 계산(MedCalc-Bench-Verified)에서 작은 모델은 37.9%에서 59.1%로 올랐고, 기록 조회·처방 과제(MedAgentBench)에서 26B 모델은 81.3%에서 86.3%가 됐어요. 진료 결정을 예측하는 AgentEHR에선 작은 모델 F1 점수가 10.2에서 27.7로 2.5배 넘게 뛰었어요. 다만 다른 의료 모델이나 1세대와 견준 숫자는 공개하지 않았어요.

구글은 이 모델을 진단·치료 결정에 바로 쓰지 말고, 쓰려는 용도에 맞게 개발자가 검증해야 한다고 못 박았어요. 벤치마크는 기본 능력을 보여 줄 뿐 의료 안전성을 뜻하지 않는다고 했어요. 허깅페이스에서 받을 수 있고 구글 클라우드에서도 쓸 수 있어요.
