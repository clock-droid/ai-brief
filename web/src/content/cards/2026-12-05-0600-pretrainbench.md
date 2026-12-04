---
title: "에이전트에 H100 16장·24시간 주고 사전학습 맡기니…제미나이 4 네온 1위"
date: 2026-12-05T06:00:00+09:00
category: agents
sources:
  - name: X (@maksym_andr)
    url: https://x.com/maksym_andr/status/2128897445673234587
    published: 2026-12-04T17:01:18+00:00
  - name: PreTrainBench — Can Agents Automate Pre-Training?
    url: https://pretrainbench.org/blog/can-agents-automate-pretraining/
  - name: PostTrainBench (arXiv, 배경)
    url: https://arxiv.org/abs/2603.08640
tweet:
  author: Maksym Andriushchenko
  handle: maksym_andr
  text: "⚡Today we release PreTrainBench: Can Agents Automate Pre-Training? We give agents 16 H100 GPUs, 24 hours, and full freedom over the model size, architecture, data, etc. The goal is to train base models that score well on 22 few-shot benchmarks in language, knowledge, math, and… pic.twitter.com/EDFcKAMIaI"
  url: https://x.com/maksym_andr/status/2128897445673234587
---

AI 에이전트가 언어 모델을 처음부터 혼자 사전학습할 수 있는지 재는 벤치마크 '프리트레인벤치(PreTrainBench)'가 12월 4일 공개됐어요. 독일 튀빙겐 엘리스 연구소·막스플랑크 지능시스템연구소의 막심 안드리우셴코(Maksym Andriushchenko) 팀이 만들었고, 에이전트마다 H100 GPU 16장(8장짜리 기계 2대)과 24시간을 줬어요. 1위는 제미나이 4 네온(평균 35.6점), 2위는 GPT-6.2 아스트라(34.7점)였어요.

**뭘 시험한 거야?**

과제는 단순해요. 이미 학습된 모델을 쓰지 말고, 데이터·토크나이저·구조·모델 크기·학습량을 모두 스스로 정해 가장 좋은 기반 모델을 만들라는 것. 결과 모델은 언어·지식·수학·코드 22개 퓨샷 과제(0점=찍기, 100점=완벽)와 처음 보는 글의 예측 정확도(BPB, 바이트당 비트)로 채점했어요. 같은 팀은 앞서 후학습을 맡기는 '포스트트레인벤치'를 냈는데, 이번이 재귀적 자기 개선(AI가 AI 개발을 맡는 것)의 공개 지표를 만들려는 세 번째 벤치마크라고 해요.

**결과에서 눈에 띄는 건?**

제미나이 4 네온의 한 실행은 6시간을 실험에 쓴 뒤 활성 파라미터 약 10억 개짜리 43억 파라미터 전문가 혼합(MoE) 모델을 학습했는데, 24번의 실행 중 학습 연산이 가장 적었는데도 개별 최고점을 냈어요. 같은 점수를 사람이 만든 공개 학습 레시피(델파이)로 얻으려면 약 17.8배 연산이 든다는 계산이에요. GPT-6.2 아스트라는 연산을 최대한 쓰는 쪽을 택했고요. 페이블 5.2는 평균 26.47점으로 오퍼스 5.5(31.78점)보다 낮아 하이쿠 5.5 수준이었어요. 연구팀은 앤트로픽이 페이블에 추가 안전장치를 뒀다고 밝힌 점을 언급하면서도, 그게 차이의 이유인지는 이번 실험으로 알 수 없다고 했어요. 손실(BPB)이 벤치마크 점수를 잘 예측하지 못한다는 점도 결과로 꼽았어요.

**어디까지 믿어도 돼?**

에이전트당 세 번만 돌렸고, 새로운 방법을 스스로 고안한 에이전트는 없었다고 해요. 최근 기법을 골라 조합했을 뿐이고, 24번 중 16번은 웹 검색을 아예 하지 않았어요. 학습 데이터와 공개 벤치마크 문항이 0.3~4.5% 겹쳤지만, 겹친 문항을 빼도 점수 변화는 최대 0.54점이고 순위는 그대로였다고 밝혔어요.
