---
title: "딥마인드, 논문을 데이터셋으로…인용 검증 도구 F1 0.65"
date: 2026-12-02T03:00:00+09:00
category: science
sources:
  - name: Google DeepMind — Accurate scientific data curation and citation verification with Google Antigravity
    url: https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/
    published: 2026-12-01T16:58:29+00:00
figure:
  src: https://lh3.googleusercontent.com/wTYAcvno62y_E_JeKB-vfj318fpckfdRp-pyWXWLCmFC1q4Dty9HUHA1WV_Abr0DnNkSrsb-CyoEGc3YFST_ngjWC8fvuDp8odDjZQwldD9hdbW7dA=w1440
  alt: "왼쪽은 에이전트 작업 기록, 오른쪽 위는 추출된 위도·경도 표, 아래는 원문 PDF에서 해당 좌표가 상자로 표시된 화면"
  caption: "데이터셋 큐레이터 화면. 표의 값을 누르면 원문 논문의 해당 위치가 상자로 표시됨"
  credit: Google DeepMind
  url: https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/
  width: 1440
  height: 914
---

구글 딥마인드가 에이전트 작업대 안티그래비티(Antigravity)에 과학 문헌용 도구 세 가지를 붙였어요. 논문 수백 편에서 숫자를 뽑아 데이터셋으로 만드는 '데이터셋 큐레이터(Dataset Curator)', 원고의 참고문헌이 실제로 있는지와 인용한 문장을 정말 뒷받침하는지 따지는 '인용 검사기(Citation Checker)', 공개된 논문 파일만 찾아오는 '페이퍼 파인더(Paper Finder)'예요. 12월 1일 공개했고 지금 바로 쓸 수 있어요.

**왜 필요해?**

메타분석이나 생물 데이터베이스를 만들려면 연구자가 논문 표·그림·부록을 하나하나 열어 값을 옮겨 적어야 했는데요. 큐레이터는 연구자와 에이전트가 먼저 어떤 항목을 뽑을지 틀(스키마)을 함께 정하고, 여러 하위 에이전트가 나눠 값을 뽑아요. 뽑은 값마다 원문 문장과 페이지 위치가 붙어 있어 클릭하면 원문의 해당 부분이 표시된다고. 사람이 검토할 수 있게 만든 게 핵심인 셈이에요.

**얼마나 정확해?**

전문가가 직접 만든 기준 데이터 12종(논문 1,036편)에서 제미나이 4 카본(Carbon)은 F1(정확도와 빠뜨림을 함께 보는 점수, 1이 만점) 0.65를 논문당 약 1.05달러에, 제미나이 4 네온(Neon)은 0.63을 약 0.38달러에 냈어요. 인용 검사기는 논문 17편, 참고문헌 969개에서 '없는 문헌'을 잡을 때 정밀도 90.2%, 재현율 70.1%였어요. 식물학자 소피앙 카문(Sophien Kamoun)은 식물 면역 수용체 410개를 일주일 안에 데이터베이스에 더했다고 했어요.

다만 F1 0.65는 뽑은 값의 상당수를 여전히 사람이 확인해야 한다는 수준이고, 모든 수치는 딥마인드 자체 평가예요. 유료·로그인 논문은 열지 않아 그런 논문이 많은 분야에선 범위가 좁아져요.
