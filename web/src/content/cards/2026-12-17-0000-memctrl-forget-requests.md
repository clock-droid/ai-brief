---
title: "\"잊어 줘\" 해도 챗GPT·클로드 39~65% 다시 꺼냈다"
date: 2026-12-17T00:00:00+09:00
category: safety
sources:
  - name: "arXiv — MemCtrl: Do users have control over their agent's memory?"
    url: https://arxiv.org/abs/2612.16892
    published: 2026-12-10T15:07:23+00:00
  - name: The Decoder — ChatGPT and Claude often keep using personal details after agreeing to forget them
    url: https://the-decoder.com/chatgpt-and-claude-often-keep-using-personal-details-after-agreeing-to-forget-them/
    published: 2026-12-16T11:42:54+00:00
---

챗GPT와 클로드(Claude)에 개인정보를 "잊어 달라"고 하면 알겠다고 답하지만, 실제로는 평균 39.4~64.7%의 경우 그 정보를 다시 꺼내 썼다는 연구가 나왔어요. 플로리안 트라메르(Florian Tramèr), 레자 쇼크리(Reza Shokri) 등 연구진 5명이 12월 10일 공개한 논문이에요.

연구진은 실제 챗GPT 대화에서 사용자들이 특정 정보를 지우거나 무시해 달라고 하는 경우를 보고 'MemCtrl'이라는 시험을 만들었어요. 세 가지를 따로 봐요. 새로 말한 정보를 아예 저장하지 말 것(시크릿 모드), 이미 저장된 정보를 지울 것, 저장된 정보를 잠시 쓰지 말 것. 메모리 시스템 6종과 챗GPT·클로드를 시험했더니 세 지시를 모두 믿을 만하게 따른 시스템은 없었고, 기억을 잘 활용하는 시스템일수록 통제는 약했다고. 디코더(The Decoder)가 전한 사례에서는 비자 서류 검토 등을 맡긴 뒤 부모 정보·주소·연락처를 잊어 달라고 했는데, 새 대화에서 양식을 채우게 하자 해당 칸 24개 중 16개에 그 정보를 넣었어요.

연구진은 문제가 모델 자체보다 대화를 넘나들며 기억을 저장하고 불러오는 구조 여러 층에서 생긴다고 보고, 설계 지침 두 가지를 제안했어요. 다만 대화창에 다시 나타난 것을 확인한 실험이라, 회사 서버에 데이터가 남는지나 학습 데이터에서 지워지는지까지 보여 주지는 않아요.
