---
title: "미니맥스 M4, 2.74조 파라미터…\"화웨이 칩에서 GB300의 3배 처리량\" 주장"
date: 2026-12-04T03:00:00+09:00
category: models
sources:
  - name: X (@MiniMax_AI)
    url: https://x.com/MiniMax_AI/status/2128508504067436763
    published: 2026-12-03T15:15:47+00:00
  - name: MiniMax — MiniMax M4 공식 블로그
    url: https://www.minimax.io/blog/m4
    published: 2026-12-03T15:00:00+00:00
  - name: "Geopolitechs — MiniMax M4: China's First Trillion-Parameter AI Model Since the Latest US Chip Curbs"
    url: https://www.geopolitechs.org/p/minimax-m4-chinas-first-trillion
    published: 2026-12-03T18:00:00+00:00
  - name: The Next Web — MiniMax shares jump 19% as its M4 model targets Huawei's AI chips
    url: https://thenextweb.com/news/minimax-m4-2-7-trillion-model-huawei-ascend-chips
    published: 2026-12-03T16:58:00+00:00
  - name: Techmeme (블룸버그 헤드라인)
    url: https://www.techmeme.com/261203/p42#a261203p42
    published: 2026-12-03T16:00:00+00:00
tweet:
  author: MiniMax (official)
  handle: MiniMax_AI
  text: "Introducing MiniMax M4: Scaling Intelligence Under Compute Constraints 2.74T parameters. 66B active. 1M context. Beyond a Single Chip Ecosystem. A fundamentally new architecture that reduces HBM dependence and unlocks more computing power across diverse hardware ecosystems. A… pic.twitter.com/c8zTFLAS8d"
  url: https://x.com/MiniMax_AI/status/2128508504067436763
---

중국 미니맥스(MiniMax)가 12월 3일 총 2.74조 개 파라미터의 새 모델 M4를 내놓으면서, 화웨이 어센드 950DT 칩에서 엔비디아 GB300보다 효율적으로 돌아간다고 주장했어요. 미국이 11월 중국 기업의 해외 엔비디아 칩 원격 사용을 막은 뒤 처음 나온 중국 대형 모델이에요. 홍콩 증시의 미니맥스 주가는 이날 19% 올랐다고.

**뭐가 새로워?**

M4는 질문마다 전체 중 660억 개 파라미터만 쓰는 전문가 혼합(MoE) 구조이고, 한 번에 100만 토큰을 읽어요. 핵심은 고대역폭 메모리(HBM)를 덜 쓰는 설계예요. 모델이 앞서 읽은 내용을 담아 두는 KV 캐시는 원래 칩 옆의 비싼 HBM에 두는데요. M4는 대부분을 SSD로 내려보내고, 당장 필요한 부분만 HBM에 남긴 채 다음에 쓸 것을 앞 층 계산과 겹쳐 미리 불러온다고 해요. 68개 어텐션 층을 모두 희소 어텐션(MSA2)으로 바꿔 토큰당 KV 캐시도 전작의 4분의 1로 줄였다고. 책상(HBM)이 좁으면 서류 대부분을 캐비닛(SSD)에 두고 필요한 것만 꺼내 쓰는 방식인 것.

**화웨이 칩 성능은 어디까지 믿어도 돼?**

미니맥스는 950DT 한 장이 사용자당 초당 100토큰을 유지하며 초당 1,589토큰을 낸다고 밝혔어요. 세미애널리시스가 측정한 GB300 위의 키미 K3.1보다 처리량이 3배라는 건데, 950DT의 HBM은 GB300의 절반, 연산력은 13%라고 해요. 다만 모델도 하드웨어도 다른 비교이고, M4가 키미보다 활성 파라미터가 적다는 점을 Geopolitechs가 짚었어요. 외부 재현도 아직 없어요.

성능은 Vals AI 종합 점수에서 큐원 4 맥스와 거의 같았고(61.65% 대 61.66%) 비용은 4분의 1 수준이었어요. 반면 장시간 코딩 과제(SWE-Marathon)에선 44%로 GPT-6.2 아스트라(80.8%)와 30점 넘게 벌어졌고, 미니맥스도 해외 최고 모델과 "상당한 격차"가 남았다고 인정했어요. 가격은 입력 100만 토큰당 0.8달러, 출력 3.1달러예요. 가중치는 외부 안전 평가를 마친 뒤 몇 주 안에 공개하겠다고 했고, 공개판에선 일부 사이버보안 능력을 낮췄다고 밝혔어요. 다만 원문(블룸버그, 유료)은 확인하지 못했고 미니맥스 공식 블로그와 Geopolitechs·TNW 보도 기준이에요.
