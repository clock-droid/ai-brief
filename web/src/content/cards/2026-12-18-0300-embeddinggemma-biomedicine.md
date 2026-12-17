---
title: "구글 '임베딩젬마 바이오메디슨' 공개…33개 중 32개 벤치 앞서"
date: 2026-12-18T03:00:00+09:00
category: medicine
sources:
  - name: Google 블로그 — Introducing EmbeddingGemma for Biomedicine
    url: https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/
    published: 2026-12-16T17:00:00+00:00
  - name: X (@sundarpichai)
    url: https://x.com/sundarpichai/status/2133608343839400353
  - name: X (@GoogleDeepMind)
    url: https://x.com/GoogleDeepMind/status/2133608264688345258
tweet:
  author: Sundar Pichai
  handle: sundarpichai
  text: "EmbeddingGemma for Biomedicine is our open, lightweight, multimodal embedding model for biomedical developers. It unifies medical images, clinical text, and single-cell data to help developers build private classification, search, and retrieval for health agents without… pic.twitter.com/7G05x77rAh"
  url: https://x.com/sundarpichai/status/2133608343839400353
---

구글이 의료 데이터 전용 오픈 임베딩 모델 '임베딩젬마 바이오메디슨(EmbeddingGemma for Biomedicine)'을 공개했어요. 의료 영상, 진료 기록 같은 임상 텍스트, 단일 세포 유전자 발현 데이터를 한 공간에 담는 모델인데, 병원 서버나 노트북, 스마트폰에서 인터넷 없이도 돌아갈 만큼 작다는 게 핵심이에요. 가중치는 허깅페이스·캐글에서 받을 수 있어요.

**임베딩 모델이 뭐야?**

글이나 그림을 숫자 묶음(벡터)으로 바꿔, 뜻이 비슷한 것끼리 가까이 놓이게 하는 모델이에요. 도서관 사서가 책을 주제별로 꽂아 두는 것과 비슷한데요. 이렇게 해 두면 "이 엑스레이와 비슷한 과거 사례"나 "이 증상과 관련된 지침"을 빠르게 찾을 수 있어요. 구글은 기존 범용 임베딩 모델이 주로 웹 글과 일상 사진으로 학습해 의학 용어나 임상 약어를 잘 못 잡는다고 짚었어요. 여기에 환자 정보는 병원 방화벽 밖으로 나가면 안 된다는 제약까지 있어 '작고 로컬에서 도는 의료용'이 필요했다는 것.

**얼마나 작고, 얼마나 잘해?**

필요한 부분만 골라 쓰게 나눠 놨어요. 텍스트만 쓰면 2억 7천만 매개변수(메모리 약 550MB), 텍스트와 영상을 함께 쓰면 4억 4천만 매개변수(약 880MB)이고, 압축한 기기용 버전은 200MB 아래부터 있다고. 한 번에 8,192토큰을 읽어 판독 보고서 한 편이나 유방 촬영 네 장을 통째로 넣을 수 있어요.

성적은 구글 모델 카드 기준으로 의료 벤치마크 33개 중 32개에서 비교 모델을 앞섰어요. 영상·임상 텍스트 27개 과제 중 26개에서 크기가 거의 두 배인 구글의 이전 의료 모델 메드시그립(MedSigLIP)을 넘었고, 단일 세포 과제 6개에서는 진포머(Geneformer) 같은 전용 모델보다 나았다고 해요. 의료 언어 모델 메드젬마 2(MedGemma 2)와 짝지어 쓰면, 가상 건강 기록 질의응답에서 관련 기록 상위 5개만 찾아 줘도 정확도가 95.0%로, 관련 기록을 전부 넣어 줬을 때(97.4%)에 가까웠다고 밝혔어요.

다만 모든 수치는 구글이 직접 잰 것이고, 건강 기록 질의응답은 실제 환자 기록이 아니라 구글이 만든 합성 데이터로 시험한 결과예요.
