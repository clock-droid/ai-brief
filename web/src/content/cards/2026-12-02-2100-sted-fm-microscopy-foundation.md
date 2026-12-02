---
title: "초고해상도 현미경 사진 100만 장 학습한 'STED-FM'"
date: 2026-12-02T21:00:00+09:00
category: science
sources:
  - name: "Nature Methods — A self-supervised foundation model for robust and generalizable representation learning in STED microscopy"
    url: https://www.nature.com/articles/s41592-026-03358-6
    published: 2026-12-02T00:00:00+00:00
  - name: "Nature Methods — Research Briefing: A foundation model with applications in super-resolution STED microscopy"
    url: https://www.nature.com/articles/s41592-026-03357-7
    published: 2026-12-02T00:00:00+00:00
  - name: 노벨상 — 2014년 화학상 보도자료 (배경)
    url: https://www.nobelprize.org/prizes/chemistry/2014/press-release/
---

캐나다 라발대(Université Laval) 연구진이 초고해상도 현미경 사진 약 100만 장으로 학습한 기초 모델 'STED-FM'을 12월 2일 네이처 메서즈(Nature Methods)에 발표했어요. 사진마다 사람이 일일이 정답을 달지 않아도, 이 모델 하나를 바탕으로 분류·분할·잡음 제거부터 현미경 자동 조작까지 여러 일을 할 수 있다고 해요.

STED(유도 방출 억제) 현미경은 빛의 회절 한계보다 작은 세포 속 구조를 보게 해 준 기술이에요. 이 공로로 슈테판 헬(Stefan Hell) 등이 2014년 노벨 화학상을 받았어요. 문제는 AI 쪽이었는데요. 일반 사진으로 학습한 모델은 이런 특수한 현미경 사진에선 잘 안 통하고, 정답을 단 데이터는 적었어요. 연구진은 사진 일부를 가리고 나머지로 복원하게 하는 방식(마스크 자동 부호화)으로 비전 트랜스포머를 학습시켜 이 문제를 피했다고.

연구진에 따르면 STED-FM은 분류·분할에 필요한 정답 데이터를 크게 줄였고, 잡음 제거와 확산 모델의 이미지 생성 품질도 높였어요. 특징을 조금씩 바꿔 보며 눈에 잘 안 띄는 나노 구조와 표현형 차이를 찾는 데도 썼고, 구조를 찾아내는 기능은 현미경 자동 촬영 과정에 직접 넣었다고 해요.

다만 STED라는 한 가지 현미경 방식에 맞춘 모델이고, 성능 수치는 논문 초록에 "크게 줄였다"는 수준으로만 나와 있어요. 본문(유료)은 확인하지 못했고 네이처 메서즈 초록과 연구 요약 기준이에요.
