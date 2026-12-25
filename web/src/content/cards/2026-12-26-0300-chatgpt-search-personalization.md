---
title: "오픈AI, 챗GPT 검색에 쓰는 개인정보 공개"
date: 2026-12-26T03:00:00+09:00
category: tech
sources:
  - name: OpenAI Help — ChatGPT search recommendation, ranking, and personalization
    url: https://help.openai.com/en/articles/20001763-chatgpt-search-recommendation-ranking-and-personalization
  - name: The Decoder — OpenAI explains how your personal data shapes what ChatGPT finds on the web
    url: https://the-decoder.com/openai-explains-how-your-personal-data-shapes-what-chatgpt-finds-on-the-web/
    published: 2026-12-25T14:32:20+00:00
---

오픈AI가 챗GPT 검색이 어떤 기준으로 결과를 고르고, 사용자의 어떤 정보가 검색에 영향을 주는지 정리한 도움말 문서를 새로 냈어요. 요점은 메모리(기억) 기능을 꺼도 개인화가 완전히 꺼지지는 않는다는 거예요.

챗GPT는 최근 메시지와 대화 흐름을 묶어 검색어 하나 이상으로 바꾸고, 결과는 관련성·최신성·의도 세 가지로 순위를 매긴다고 해요. 메모리가 켜져 있으면 과거 대화, 저장된 기억, 맞춤 지시, 라이브러리·스페이스의 파일, 연결된 앱까지 검색어와 답에 반영돼요. 꺼도 같은 대화의 앞선 메시지, 맞춤 지시, 연결된 앱, 위치는 여전히 쓰여요. 위치는 대개 IP 주소로 국가·주·도시 수준을 추정하고, 기기의 정밀 위치는 선택이며 기본값은 꺼짐이에요.

The Decoder에 따르면 검색엔 오픈AI 자체 색인과 빙(Bing), 일부 실험에선 구글 같은 외부 검색 업체가 함께 쓰이고, 지역 결과를 위해 대략의 위치가 외부 업체에 넘어갈 수 있어요. IP 주소와 계정 정보는 넘기지 않는다고 했어요. 개인화 없이 검색하려면 임시 채팅을 열고 첫 메시지 전에 '개인화 안 함(Unpersonalized)'을 고르면 돼요. 유럽경제지역(EEA)에선 메모리가 기본으로 꺼져 있어요.
