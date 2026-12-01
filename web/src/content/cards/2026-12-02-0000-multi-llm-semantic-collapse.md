---
title: "LLM끼리 1,000번 대화하면 말은 늘고 뜻은 좁아진다"
date: 2026-12-02T00:00:00+09:00
category: models
sources:
  - name: Nature Machine Intelligence — Multi-large language model systems exhibit robust semantic collapse
    url: https://www.nature.com/articles/s42256-026-01345-2
    published: 2026-12-01T14:27:03+00:00
  - name: GitHub — semantic-collapse-replication (논문 코드)
    url: https://github.com/TeerryKkkk/semantic-collapse-replication
figure:
  src: https://media.springernature.com/lw1200/springer-static/image/art%3A10.1038%2Fs42256-026-01345-2/MediaObjects/42256_2026_1345_Fig1_HTML.png
  alt: "세 에이전트가 이야기를 주고받는 예시, 대화 시점별 의미 위치를 점으로 찍은 지도, 라운드에 따라 누적 어휘는 늘고 의미 다양성 지표는 낮게 머무는 선그래프"
  caption: "딥시크-V3 세 개가 1,000라운드 대화한 실험. 누적 어휘(왼쪽 아래)는 계속 늘지만 의미 다양성(가운데·오른쪽)은 0.2 안팎에 머묾"
  credit: Kong et al., Nature Machine Intelligence
  url: https://www.nature.com/articles/s42256-026-01345-2
  width: 1200
  height: 639
---

여러 대형언어모델(LLM)을 서로 대화하게 놔두면, 쓰는 단어는 갈수록 다양해지는데 다루는 뜻은 오히려 한곳으로 모인다는 논문이 12월 1일 네이처 머신 인텔리전스(Nature Machine Intelligence)에 실렸어요. 토론토대·시카고대·칭화대 연구진(제임스 에번스(James Evans) 등)은 이를 '의미 붕괴(semantic collapse)'라고 불렀고, 막아 보려고 시도한 13가지 방법 중 어느 것도 확실히 되돌리지 못했다고 밝혔어요.

**무슨 실험이었어?**

AI 에이전트 여럿이 서로의 출력을 받아 계속 이어 쓰는 구조는 요즘 자동 연구·글쓰기에 널리 쓰여요. 연구진은 같은 모델 세 개가 함께 상상의 정원을 꾸미는 식의 열린 대화를 200~1,000라운드 이어 가게 했어요. 그림처럼 딥시크-V3(DeepSeek-V3) 실험에서 누적 어휘는 1,000라운드 동안 수천 개까지 늘었지만, 문장의 뜻을 숫자 벡터로 바꿔 잰 의미 다양성은 낮은 수준에서 거의 움직이지 않았어요. 겉으로는 새 표현이 쏟아지는데 속으로는 비슷한 얘기를 맴돈 것. 이 경향은 모델 계열이 달라도 나타났고, 재학습이나 가중치 변경 없이도 생겼다고 해요.

**고칠 수는 없어?**

연구진은 샘플링 온도 같은 생성 설정, 프롬프트 설계, 에이전트 구성 바꾸기, 모델 내부 활성값을 직접 조정하는 방법, 강화학습까지 13가지를 시험했어요. 겉 단어의 다양성은 바뀌었지만 의미 수렴은 꾸준히 되돌리지 못했어요. 내부 분석에서는 드문 토큰이 점점 사라지는 현상 등이 붕괴와 함께 나타났고, 연구진은 이것이 정렬(alignment) 학습이나 서로 맞춰 주는 성향만의 탓이 아니라 앞 토큰을 보고 다음 토큰을 고르는 자기회귀 생성 자체의 성질과 맞아떨어진다고 봤어요.

다만 이 결론은 외부 입력 없이 AI끼리만 닫힌 고리로 대화하는 조건에서 나온 거예요. 연구진도 결과의 범위를 "닫힌 고리 환경에서" 여러 LLM이 열린 탐색을 이어 가는 능력에 대한 제약으로 한정했어요. 사람이나 새 자료가 중간에 들어오는 시스템에서도 같은지는 이번 논문이 답하지 않아요.
