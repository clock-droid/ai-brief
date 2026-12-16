---
title: "양자 복잡도 정리 'MIP*=RE', 클로드로 린 검증 완료"
date: 2026-12-17T09:00:00+09:00
category: science
sources:
  - name: Prove2Me 블로그 — MIP* = RE has been formalized in Lean
    url: https://prove2.me/blog/mip-star-equals-re
    published: 2026-12-15
  - name: X (@prove2memath)
    url: https://x.com/prove2memath/status/2133004197486268752
  - name: GitHub — vidick/MIPRE-formalization
    url: https://github.com/vidick/MIPRE-formalization
  - name: arXiv — MIP*=RE (Ji, Natarajan, Vidick, Wright, Yuen)
    url: https://arxiv.org/abs/2001.04383
  - name: arXiv — Long-horizon autoformalization of a core theorem underlying MIP* = RE
    url: https://arxiv.org/abs/2609.19814
    published: 2026-09-17
tweet:
  author: Prove2Me
  handle: prove2memath
  text: "MIP* = RE is now formalized in Lean. This landmark theorem proves that quantum entangled provers can decide the halting problem, and refutes Connes' embedding conjecture. https://t.co/LJtuPsVVQn Formalize more quantum papers: https://t.co/qHOLywrec7"
  url: https://x.com/prove2memath/status/2133004197486268752
---

2020년 양자 계산 이론을 뒤흔든 정리 'MIP*=RE'가 컴퓨터 증명 검사기 린(Lean)으로 처음부터 끝까지 검증됐어요. 린 검증 수학 플랫폼 프루브투미(Prove2Me)가 12월 15일 알렸고, 작업을 이끈 원논문 저자 토마스 비딕(Thomas Vidick)은 실제 형식화 작업의 대부분을 클로드 오퍼스 5.5(Claude Opus 5.5)가 했다고 밝혔어요.

**MIP*=RE가 뭐야?**

검증자 한 명이 서로 얽힘(entanglement)을 공유한 양자 증명자 여럿에게 질문해 답을 확인하는 방식(MIP*)으로, 어떤 문제까지 판정할 수 있느냐는 질문이에요. 답은 '튜링 기계가 결국 멈추는지 묻는 정지 문제' 수준(RE)까지 된다는 것이었어요. 컴퓨터로는 원래 풀 수 없다고 알려진 문제인데, 얽힌 증명자 둘이면 검증자를 설득할 수 있다는 놀라운 결과였던 것. 이 정리는 작용소 대수의 오래된 난제 '콘 매장 추측(Connes' embedding conjecture)'을 반증하는 결과로도 이어졌어요.

**이번엔 뭐가 검증됐어?**

비딕의 저장소에 따르면 튜링 기계를 비국소 게임으로 바꿔, 멈추는 기계는 값 1, 멈추지 않는 기계는 값 1/2 이하인 게임으로 보내는 계산 가능한 사상이 있다는 주정리가 증명됐어요. 증명 안에 '나중에 채움(sorry)'이 없고, 린 기본 공리 셋 말고 다른 가정도 쓰지 않았다고. 린 검증 수학 등록소 팔로마(Palomar)가 10월 9일 이 결과를 새 환경에서 다시 빌드하고 독립 검사기 둘로 재확인해 등록했어요. 같은 개발에서 '앨더스-라이언스 추측(Aldous–Lyons conjecture)'이 거짓이라는 최근 결과까지 형식화했어요.

이번 작업은 혼자 한 것이 아니에요. 핵심 부품인 저차수 검사의 양자 건전성은 루쓰루이(Sirui Lu)·정정펑(Zhengfeng Ji) 등이 9월 에이전트로 63일 동안 12만 6천여 줄을 만들어 형식화했고, 그 과정에서 출판된 증명의 오차 한계 몇 곳을 바로잡았다고 보고했어요. 다만 프루브투미 공지는 사람이 들인 시간이나 클로드가 맡은 부분의 비율을 숫자로 밝히지 않았어요.
