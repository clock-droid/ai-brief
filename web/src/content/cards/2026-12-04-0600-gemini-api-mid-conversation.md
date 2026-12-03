---
title: "제미나이 API, 대화 중간에 지시·도구 바꿔도 캐시 유지"
date: 2026-12-04T06:00:00+09:00
category: agents
sources:
  - name: Google — Introducing mid-conversation instructions in the Gemini API
    url: https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/
    published: 2026-12-03T18:00:00+00:00
---

구글이 12월 3일 제미나이 API에서 대화 도중 시스템 지시와 쓸 수 있는 도구를 바꾸는 기능을 공개 미리보기로 냈어요. 핵심은 바꿔도 앞부분 프롬프트 캐시(이미 처리한 입력을 저장해 두고 싸게 재사용하는 것)가 깨지지 않는다는 점이에요.

예전엔 길게 도는 에이전트가 중간에 규칙을 바꾸려면 두 가지 중 하나를 골라야 했어요. 새 지시를 사용자 메시지로 끼워 넣으면 권한이 약하고 흉내 내기도 쉬웠고, 시스템 지시나 도구 목록을 고쳐 쓰면 캐시가 무효가 돼 비용과 지연이 늘었어요. 이제는 사용자 입력 앞에 `system_input` 단계를 넣으면 맨 위 시스템 지시와 같은 권한을 갖고, 지시가 겹치면 가장 최근 것이 이긴다고. 같은 단계에서 `added_tools`·`removed_tools`로 함수 도구를 넣고 뺄 수 있어서, 로그인 여부에 따라 도구를 열거나 지출 한도를 걸어 두는 식으로 쓸 수 있다고 해요.

별도 요금은 없고 추가 지시는 일반 입력 요금, 앞선 대화는 캐시 요금이 그대로 적용돼요. 모든 제미나이 4 모델의 인터랙션 API(v1beta)에서 쓸 수 있어요. 다만 MCP 서버 도구는 아직 안 되고, 구글은 사용자에게서 온 신뢰할 수 없는 내용은 `system_input`에 넣지 말고 함수 호출 권한은 서버에서 따로 확인하라고 당부했어요.
