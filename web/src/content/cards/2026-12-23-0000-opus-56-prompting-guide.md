---
title: "앤트로픽 오퍼스 5.6 사용법: \"작은 일엔 시험 줄이고 시간 목표 주라\""
date: 2026-12-23T00:00:00+09:00
category: agents
sources:
  - name: The Decoder — How to prompt Claude Opus 5.6 according to Anthropic's new guide
    url: https://the-decoder.com/how-to-prompt-claude-opus-5-6-according-to-anthropics-new-guide/
    published: 2026-12-22T11:47:55+00:00
  - name: Anthropic — Getting the most out of Opus 5.6
    url: https://claude.dev/blog/getting-the-most-out-of-opus-5-6/
  - name: Anthropic 문서 — Prompting Claude Opus 5.6
    url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6
---

앤트로픽(Anthropic)이 새 모델 클로드 오퍼스 5.6(Claude Opus 5.6)을 잘 쓰는 법을 정리한 안내서를 냈어요. 요지는 큰 일을 맡기되 성공 여부를 확인할 기준(통과해야 할 테스트, 넘어야 할 성능 목표)을 함께 주고 방법은 모델에 맡기라는 것. 반대로 작은 일에선 오퍼스 5.6이 전작 5.5보다 검사를 많이 돌려 시간을 버린다는 약점도 인정했어요.

처방은 구체적이에요. 프로젝트 규칙 파일(CLAUDE.md)에 "바꾼 테스트는 한 번, 전체 테스트는 마지막에 한 번만 돌려라"처럼 검사 횟수를 묶어 두고, "60분 안팎을 목표로" 같은 시간 목표를 주면 긴 작업이 꽤 빨라졌다고 해요. 다만 가끔 일찍 멈추기도 했어요. 느린 명령을 병렬로 돌리라고 시키면 약 8%, 그 지시를 중간에 다시 일러 주면 약 15% 빨라졌다고. 여러 에이전트가 함께 일할 때 다른 에이전트가 반대하면 틀린 반대에도 멈추는 경향이 있어, 경고를 따르기보다 따져 보게 하고 반드시 필요한 승인 절차는 프롬프트가 아니라 코드로 강제하라고 권했어요.

모델 선택도 짚었어요. 시각 작업·컴퓨터 사용·일상 코딩엔 오퍼스 5.6을, 큰 에이전트 팀이나 며칠씩 사람 없이 도는 일엔 여전히 더 비싼 클로드 페이블 5.2(Fable 5.2)를 추천했어요. 오퍼스 5.6 가격은 입력 100만 토큰당 4달러, 출력 20달러예요. 더디코더(The Decoder)는 안내서 예시와 개발자 문서의 지시가 일부 엇갈린다고 지적했어요. 시각물은 문서처럼 "더 보기 좋게"라고 뭉뚱그려 말하면 대부분 나아졌지만 출력 토큰이 15~40% 늘었다고 해요.
