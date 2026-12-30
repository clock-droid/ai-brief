---
title: "오퍼스 5.6 30일 보관에 기업 반발 \"신뢰 붕괴\""
date: 2026-12-30T21:00:00+09:00
category: models
post: 2026-12-29-1200-claude-desktop-device-check-roundup
sources:
  - name: AI타임스 — 앤트로픽, 이번엔 기업 고객 반발...데이터 30일 보관 의무화 (디인포메이션 인용)
    url: https://www.aitimes.com/news/articleView.html?idxno=219020
    published: 2026-12-30T08:40:00+00:00
  - name: The Decoder — Anthropic limits Zero Data Retention for businesses using Claude Opus 5.6
    url: https://the-decoder.com/anthropic-limits-zero-data-retention-for-businesses-using-claude-opus-5-6/
    published: 2026-12-30T11:21:33+00:00
  - name: Claude Platform Docs — Migrating to Claude Opus 5.6 (배경)
    url: https://platform.claude.com/docs/en/models/opus-5-6/migration-guide.md
---

앤트로픽이 클로드 오퍼스 5.6(Claude Opus 5.6)부터 기업 API 고객에게 원칙적으로 30일 데이터 보관을 요구하자, 고객에게 '데이터 미보관'을 약속해 온 소프트웨어 회사들이 반발하고 있어요. 디인포메이션이 12월 29일 보도했고 AI타임스가 옮겼어요.

예전엔 입력과 답변을 저장하지 않는 '데이터 미보관(ZDR)' 조건으로 오퍼스를 쓸 수 있었는데요. 이제 그 계약이 있어도 따로 승인을 받지 못하면 보관을 켜야 하고, 아니면 요청이 거부돼요. 디코더에 따르면 API뿐 아니라 클로드 코드, AWS 베드록, 구글 클라우드, 마이크로소프트 파운드리로 쓰는 경우도 해당하고, 일반 클로드 앱 이용자는 영향이 없어요. 예외는 사내 용도나 사용자가 직접 입력하지 않는 앱이고, 오퍼스 5.5로 돌아가거나 자동 안전 검사와 ZDR을 묶은 베타 '엔터프라이즈 프런티어 세이프가드'를 쓰는 길도 있어요.

CRM 에이전트 업체 데이 AI(Day AI)의 크리스토퍼 오도넬(Christopher O'Donnell) CEO는 수백 개 고객사에 미보관을 약속해 최신 모델을 모두에게 줄 수 없게 됐다고 했고, 트윈 선(Twin Sun)의 데이브 레인(Dave Rein) CEO는 "신뢰 붕괴"라고 불렀어요. 앤트로픽은 여러 요청을 한데 모아 봐야만 드러나는 공격을 잡으려면 보관이 필요하다고 설명해요. 디코더가 옮긴 회사 설명으로는 '베스트 오브 N' 탈옥(문장을 조금씩 바꿔 수없이 보내 하나라도 뚫리길 노리는 것)이나 국가 배후 첩보가 그런 예이고, 보관한 데이터는 학습에 쓰지 않아요.

AI타임스는 기기 정보 수집 논란과 학습 연구 제한에 이어 나온 이번 반발이 오픈AI에 기회가 될 수 있다는 분석을 전했어요. 오픈AI 대변인 셰인 바우어(Shane Bauer)는 기업이 최첨단 AI와 지식재산 보호 사이에서 "선택을 강요받아선 안 된다"고 했어요. 다만 고객 이탈이 실제로 얼마나 되는지는 아직 숫자로 나오지 않았어요.
