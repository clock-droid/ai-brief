---
title: "굿파이어 \"뉴런 기반 어텐션, 될지도 모른다\" 요약"
date: 2026-12-25T03:00:00+09:00
category: safety
format: 원문 요약
summary:
  - "굿파이어가 12월 23일 중간 연구 노트에서 260억 파라미터 모델 인클링-2 미니의 어텐션 24층 모두에 '질문·열쇠 뉴런'을 달아, 모델이 어디를 볼지 정하는 과정을 뉴런 짝 단위로 읽을 수 있게 했다고 밝힘."
  - "나머지 가중치를 얼리고 24억 토큰만 학습했는데 벤치마크 8개에서 원래 모델보다 0.4~6.2%p 낮았고, 괄호 짝 맞추기·if-then·대명사 같은 짝이 뉴런 단위로 드러남."
  - "연구진은 GPQA·MMLU-프로 격차, 가벼운 학습, 약한 활성화의 해석 신뢰도를 한계로 들며 '해석 가능성이 거의 공짜'라는 생각은 추측이라고 밝힘."
sources:
  - name: Goodfire — Neuron-Based Attention Might Just Work
    url: https://www.goodfire.com/research/neuron-based-attention-might-just-work
    published: 2026-12-23T22:27:48+00:00
  - name: X (@GoodfireAI)
    url: https://x.com/GoodfireAI/status/2135864981027729411
  - name: 허깅페이스 — Goodfire/Inkling-2-Mini-QK-Neurons
    url: https://huggingface.co/Goodfire/Inkling-2-Mini-QK-Neurons
  - name: Goodfire — Neurons as an Interpretable Basis
    url: https://www.goodfire.com/research/neurons-as-an-interpretable-basis
  - name: "LessWrong — Linkpost: Neural Networks Are Already Clean Followup"
    url: https://lesswrong.com/posts/GPDhwwsFoZGwbcvdS/linkpost-neural-networks-are-already-clean-followup
figure:
  src: https://www.goodfire.com/_astro/neuron-pairs.DidzKD5u.png
  alt: "여섯 칸에 so-that, if-then, she-he, 이중 괄호, 4-5, 주어-조동사 예문이 있고 질문 뉴런이 켜진 단어에서 열쇠 뉴런이 켜진 단어로 화살표가 이어진 그림"
  caption: "질문·열쇠 뉴런 짝 여섯 개의 예. 짝을 빼면 해당 위치로 가는 어텐션이 줄어듦(예: if-then 70%→43%)"
  credit: Goodfire
  url: https://www.goodfire.com/research/neuron-based-attention-might-just-work
  width: 1252
  height: 1183
---

해석 가능성(interpretability) 연구 회사 굿파이어(Goodfire)가 12월 23일 연구 노트 「뉴런 기반 어텐션, 될지도 모른다(Neuron-Based Attention Might Just Work)」를 공개했어요. 닉 카마라타(Nick Cammarata)와 커트 티그스(Curt Tigges)가 공동 1저자이고, 회사 스스로 "중간 연구 업데이트"라고 밝힌 글이에요. 아래는 원문 흐름을 따라 요약한 거예요.

**출발점: MLP 뉴런은 읽혔다**

굿파이어는 11월 기술 보고서 「해석 단위로서의 뉴런(Neurons as an Interpretable Basis)」에서 큐원3.6(Qwen3.6) 모델의 MLP 뉴런 수천 개를 조사해, 뉴런 하나하나가 생각보다 뜻이 잘 읽힌다고 주장했어요. 가장 약한 활성화 92.2%를 꺼도 손실이 2.9%만 늘었다는 숫자도 냈는데요. 다만 공유 전문가(shared expert)를 빼고 센 숫자라 실제론 81.9%라는 재현 반론이 LessWrong에 달리기도 했어요.

문제는 어텐션이었어요. 어텐션은 문장 속 각 단어가 앞의 어느 단어를 참고할지 정하는 장치인데, 질문(query)과 열쇠(key)라는 벡터의 내적으로 점수를 매겨요. 여기엔 MLP의 뉴런처럼 하나씩 떼어 볼 단위가 없었던 것. 무엇을 옮기는지(OV 쪽)는 큐원 팀의 '게이트 어텐션'으로 이미 뉴런 비슷한 단위가 생겼고, 비어 있던 건 어디를 볼지(QK 쪽)였어요.

**무엇을 바꿨나**

굿파이어는 질문·열쇠를 만드는 자리 앞에 ReLU 뉴런 층을 끼웠어요. 128차원짜리 머리마다 뉴런 256개를 두고, 뉴런이 토큰의 7% 넘게 켜지면 벌점을 줘서 드물게 켜지게 했어요. 그러면 어텐션 점수는 '질문 뉴런 × 열쇠 뉴런' 짝들의 합이 되고, 어디를 볼지 결정을 짝 단위로 읽을 수 있게 돼요.

대상은 씽킹머신즈(Thinking Machines)의 인클링-2 미니(Inkling-2 Mini), 260억 파라미터에 24층짜리 모델이에요. 임베딩·전문가 128개·출력층은 모두 얼리고 새 질문·열쇠 부분만, 먼저 층별로 그다음 24층을 함께 원래 모델의 다음 토큰 예측을 따라가도록 24억 토큰으로 학습했어요. 공개한 체크포인트에는 강화학습을 쓰지 않았다고.

비용은 이랬어요. 추가 파라미터 약 2억5,200만 개로 모델의 1% 미만이고, 실제로 계산에 쓰이는 파라미터는 약 11.5% 늘었어요. KV 캐시 메모리는 그대로였고 생성 속도는 3~7% 느려졌다고 해요. 실제로 토큰마다 질문 뉴런 약 12개, 열쇠 뉴런 약 15개만 켜졌어요.

**성능은 얼마나 잃었나**

벤치마크 8개에서 원래 모델과 차이는 0.4~6.2%p였어요.

- GSM8K 95.4→93.9%, HumanEval 97.0→95.1%, MATH-500 97.6→95.4%: 수학·코딩은 1~2%p대 차이예요.
- MMLU-프로 78.0→73.2%, GPQA 다이아몬드 78.8→70.2%: 격차가 가장 큰 두 곳이에요. 연구진은 모델이 너무 길게 추론하다 토큰이 바닥나는 경우가 많았다고 설명했어요.

긴 문맥 찾기 과제 다섯 개 중 넷은 원래와 같았고, RULER 흔한 단어 추출만 100%에서 93.8%로 떨어졌어요. 연구진은 "해석 가능한 QK 뉴런에 상당한 대가를 치를 줄 알았는데 기분 좋게 놀랐다"고 썼어요.

**무엇이 읽혔나**

닫는 괄호는 여는 괄호 짝에 어텐션의 99%를 줬고, 그 짝 맞추기의 54%를 뉴런 짝 하나가 맡았어요. 'that'의 질문 뉴런은 'so'의 열쇠 뉴런과 짝을 지어 "so ~ that" 구문을 잡았고, 'then'은 'if'를, 조동사는 주어를, 대명사는 앞에 나온 사람을, '5'는 '4'를 찾았어요. 앞에서 본 패턴을 그대로 이어 쓰는 '인덕션 헤드(induction head)'에선 질문 뉴런들이 글자·단어 조각·내용어·작은 단어·문장부호 다섯 갈래로 나뉘어 같은 복사 일을 나눠 맡았다고 해요. 비슷하게 첫 'bat'의 동물 뜻 OV 뉴런이 두 번째 'bat'에서 새·비행 MLP 뉴런을 켜 'wing'을 예측하게 돕는 흐름도 보여 줬어요.

**연구진이 밝힌 한계**

아직 원래 모델과 같지 않고, 학습이 가벼웠다(24억 토큰, 얼린 본체, 인클링 학습 데이터 없음)는 점을 먼저 들었어요. 더 잘 학습하면 격차를 많이 줄일 수 있을 거라 보지만 보여 주진 못했다고. 모든 정보가 뉴런 하나에 담기는 것도 아니고, 약하게 켜진 활성화일수록 해석이 흐려진다고 했어요. 굿파이어는 "격차가 근본적인 건 아니라는 게 우리 추측"이라고 썼고, 해석 가능성이 거의 공짜일 수 있다는 생각도 증명이 아니라 추측이라고 못 박았어요. 선형 어텐션(큐원3.5-2B의 Gated DeltaNet)에도 이미 읽히는 뉴런이 있다는 관찰은 짧게 훑어본 수준이에요.

트윗 답글에선 이 뉴런 하나를 건드려 어디를 볼지만 바꾸고 나머지는 그대로 둘 수 있는지가 '읽힌다'와 '쓸모 있다'를 가르는 시험이라는 질문이 나왔는데, 노트에는 그 실험 결과가 아직 없어요.
