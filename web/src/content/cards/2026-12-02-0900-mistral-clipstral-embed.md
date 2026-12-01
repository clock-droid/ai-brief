---
title: "미스트랄 첫 오픈 멀티모달 임베딩, 12억 개로 6배 모델 추격"
date: 2026-12-02T09:00:00+09:00
category: models
sources:
  - name: The Decoder — Mistral releases its first open multimodal embedding model and it rivals systems six times its size
    url: https://the-decoder.com/mistral-releases-its-first-open-multimodal-embedding-model-and-it-rivals-systems-six-times-its-size/
    published: 2026-12-01T21:12:55+00:00
  - name: Hugging Face — mistralai/Mistral-Multimodal-Embed-1B
    url: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
figure:
  src: https://the-decoder.com/wp-content/uploads/2026/12/clipstral-02-overview.jpg
  alt: "영어·프랑스어·이탈리아어 문장과 고양이 영상, 픽셀 고양이 그림이 클립스트랄의 텍스트 탑·비전 탑을 거쳐 하나의 임베딩 공간에서 서로 가까운 점으로 모이는 구조도"
  caption: "클립스트랄 구조. 여러 언어의 문장과 영상·그림이 같은 공간의 가까운 자리로 묶인다"
  credit: Mistral
  url: https://the-decoder.com/mistral-releases-its-first-open-multimodal-embedding-model-and-it-rivals-systems-six-times-its-size/
  width: 1800
  height: 944
---

프랑스 미스트랄(Mistral)이 12월 1일 글·사진·영상을 한 공간에 담는 임베딩 모델 '미스트랄 멀티모달 임베드(Mistral Multimodal Embed, 내부 이름 클립스트랄 Clipstral)'를 가중치까지 공개했어요. 미스트랄의 첫 오픈 임베딩이자 첫 멀티모달 임베딩이에요.

**임베딩이 뭐야?**

글이나 그림을 숫자 묶음(벡터)으로 바꿔, 뜻이 비슷하면 가까운 자리에 놓는 모델이에요. 검색이나 사내 문서 찾기(RAG)의 밑바닥에서 "이 질문과 가장 닮은 자료"를 고르는 역할을 하는데요. 이번 모델은 "고양이가 컵으로 물을 마신다"는 문장과 그 장면을 찍은 영상을 같은 자리 근처에 놓기 때문에, 문장으로 영상을 찾거나 사진으로 글을 찾을 수 있어요. 지금까지 미스트랄 임베딩은 API로만 썼고, 가장 최근 것도 코드 전용 코드스트랄 임베드(2025년 5월)였어요.

**얼마나 잘해?**

매개변수는 12억 4천만 개로, 비전 트랜스포머·영상 인코더·텍스트 모델을 합친 구조예요. 오픈 모델 14개와 37개 시험에서 견줬더니 검색 과제에선 80억 개짜리 큐원3-VL-임베딩(Qwen3-VL-Embedding)만 앞섰다고 해요. 여섯 배 넘게 작은 모델이 그 바로 뒤에 선 것. 영어 성능을 35개 다른 언어에서도 비슷하게 낸다고 하고, 사진·영상을 원래 해상도와 비율 그대로 처리해요. H100이나 H200 한 장에서 돌아가고, 아파치 2.0 라이선스로 허깅페이스에 올라왔어요.

다만 점수는 미스트랄 기술 보고서 기준이고, 구글이 3월 낸 제미나이 임베딩 2(Gemini Embedding 2)처럼 소리까지 다루는 비공개 모델과는 비교하지 않았어요.
