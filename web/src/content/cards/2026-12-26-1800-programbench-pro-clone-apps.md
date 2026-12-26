---
title: "소스 없이 앱 37개 재현, 최고점은 소네트 5.5의 69점"
date: 2026-12-26T18:00:00+09:00
category: agents
post: 2026-12-26-1800-programbench-pro-summary
sources:
  - name: The Decoder — Researchers test AI agents on cloning popular open-source software without source code
    url: https://the-decoder.com/researchers-test-ai-agents-on-cloning-popular-open-source-software-without-source-code/
    published: 2026-12-26T08:12:33+00:00
  - name: "arXiv — ProgramBench Pro: Can Coding Agents Rebuild Real-World GUI Applications?"
    url: https://arxiv.org/abs/2612.33947
    published: 2026-12-21T00:00:00+00:00
  - name: TechNode Global (PR Newswire) — Einsia AI Open-Sources ProgramBench Pro
    url: https://technode.global/prnasia/einsia-ai-open-sources-programbench-pro-to-evaluate-coding-agents-ability-to-build-real-world-software-from-scratch/
    published: 2026-12-23T00:00:00+00:00
figure:
  src: https://arxiv.org/html/2612.33947v1/case_studies_fig.png
  alt: "원본 프로그램과 AI가 다시 만든 프로그램 화면을 나란히 놓은 네 쌍. Gitea와 Strawberry는 성공, SVG-edit와 Gnumeric은 실패 표시"
  caption: "원본(왼쪽)과 AI 구현(오른쪽). 위 두 쌍은 같은 동작을 재현했고, 아래 두 쌍은 육각형 대신 별을 그리거나 차트를 만들지 못해 실패"
  credit: ProgramBench Pro 논문
  url: https://arxiv.org/html/2612.33947v1
  width: 2029
  height: 960
---

코딩 AI에게 소스 코드 없이 실제 오픈소스 앱을 처음부터 다시 만들게 했더니, 가장 잘한 모델도 사용 시나리오의 69%만 통과했어요. 상하이자오퉁대·UCL 등과 AI 회사 아인시아(Einsia AI)가 만든 벤치마크 '프로그램벤치 프로(ProgramBench Pro)' 결과로, 1위는 클로드 소네트(Claude Sonnet) 5.5(최대 추론 설정)의 69.1점이었어요. 논문은 12월 21일 arXiv에 올라왔고, 더디코더(The Decoder)가 26일 해설했어요.

**무엇을 시켰어?**

오디오 편집기 오대서티(Audacity), 깃 호스팅 서비스 기티(Gitea), 문헌 관리 도구 조테로(Zotero)처럼 오래 다듬어진 앱 37개가 대상이에요. AI는 원본 앱을 켜서 눌러 볼 수만 있고, 소스 코드도 기능 목록도 숨겨진 시험 문제도 받지 못해요. 시간은 8시간. 채점은 "풀 리퀘스트를 승인하고 병합한다" 같은 한 사용 장면을 단위로, 화면에 보이는 것과 뒤에서 실제로 바뀐 데이터를 모두 확인해 하나라도 틀리면 그 장면은 0점이에요. 예전 벤치마크가 이미 있는 코드의 버그를 고치거나 명령줄 도구만 재현하게 했다면, 이번엔 화면이 있는 완성품 전체를 만들게 한 것.

**누가 얼마나 했어?**

모델 11개를 설정 21가지로 돌렸는데요. 소네트 5.5 다음은 GPT-6 아스트라(Astra) 67.4점, 클로드 오퍼스(Opus) 5.5 67.2점, GPT-6.1 솔(Sol) 64.6점이었고, 나머지 7개 모델은 최고 설정에서도 35점 아래였어요. 값 차이는 컸어요. 소네트 5.5는 앱 하나에 평균 580.1달러를 썼고, 솔은 38달러로 4.5점 낮은 점수를 냈다고. 터미널 앱은 80~86점대로 쉬웠지만, 오디오·이미지 편집 같은 데스크톱 미디어 앱은 47~52점대에 머물렀어요.

**어디까지 믿어도 돼?**

AI가 스스로 짠 시험은 평균 97.2% 통과했지만 같은 결과물의 실제 점수는 평균 46.0점이었어요. 저자들은 모델이 이미 본 동작만 시험하고, 탐색하지 않은 기능이나 변형은 코드에도 시험에도 빠진다고 분석했어요. 화면 동작 채점은 또 다른 AI(키미 K3)가 맡았는데, GPT-6.1 솔로 바꿔 채점해도 순위는 같았다고 해요. 다만 아직 동료 심사를 거치지 않은 원고예요.
