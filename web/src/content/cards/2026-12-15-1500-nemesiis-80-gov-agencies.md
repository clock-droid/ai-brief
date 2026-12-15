---
title: "IIS 결함 '네메시스' 악용, 美 정부기관 80여 곳 노려"
date: 2026-12-15T15:00:00+09:00
category: safety
post: 2026-12-12-0900-us-states-ai-cyberattack-roundup
sources:
  - name: AI타임스 — NASA·에너지부 등 미 정부기관 80여곳, 대규모 AI 해킹 공격에 노출 (로이터 인용)
    url: https://www.aitimes.com/news/articleView.html?idxno=218449
    published: 2026-12-15T03:00:48+00:00
  - name: "Techmeme — Researchers: hackers used a Microsoft .NET flaw to target 80+ government agencies (Politico)"
    url: https://www.techmeme.com/261214/p56#a261214p56
    published: 2026-12-15T02:45:01+00:00
  - name: Politico — hackers Microsoft NemesIIS vulnerability
    url: https://www.politico.com/news/2026/12/14/hackers-microsoft-nemesiis-vulnerability-01210254
  - name: Cybersecurity Dive — Attackers exploit critical Microsoft vulnerability hours after disclosure
    url: https://www.cybersecuritydive.com/news/attackers-critical-microsoft-vulnerability-hours-disclosure/876837/
    published: 2026-12-09
---

일주일 전 패치된 마이크로소프트 IIS 웹서버 결함 '네메시스(NemesIIS)'가 미국 정부기관을 겨냥한 대규모 공격에 쓰였어요. 로이터는 12월 14일(현지시간) 연방·주·지방 정부기관 80곳 넘게 표적이 됐다고 보도했고, 이름이 나온 곳만 해도 미 항공우주국(NASA), 에너지부, 특허상표청(USPTO), 국립공원관리청, 오크리지 국립연구소, 연방법원이에요.

**일주일 사이 뭐가 커졌어?**

이 결함은 12월 8일 정기 패치 때 고쳐졌는데, 보안업체 서치라이트 사이버가 OpenAI 코덱스와 보안 모델로 찾아낸 것이었어요(카드: 2026-12-09-0900-searchlight-codex-dotnet-rce). 패치 36시간 만에 전 세계 서버 약 1,579대가 뚫렸다는 집계가 나왔을 때만 해도(카드: 2026-12-10-1500-nemesiis-exploited-36h) 피해는 주로 기업 서버였는데요. 이번엔 표적 명단에 미 정부기관이 줄줄이 올랐어요. 보안 연구자 아누라그 센(Anurag Sen)은 이 결함에 노출된 미국 정부 웹서버가 최소 1,800대라고 봤어요.

공격이 드러난 경위도 특이해요. 공격자들이 자기 AI 해킹 시스템을 인터넷에 그대로 열어 둔 게 발견됐고, 허드슨 록(Hudson Rock)과 인프라워치(InfraWatch)가 이를 분석해 표적과 침입 기록을 찾아냈어요. AI타임스가 전한 로이터 보도로는 공격자들이 AI 해킹 도구 '아텍스(Artex)'로 공격 과정을 자동화해 규모를 키웠다고. 결함을 찾는 데가 아니라 악용을 자동화하는 데 AI가 쓰였다는 설명이에요.

**피해는 어디까지 확인됐어?**

특허상표청은 침입을 확인했지만 영향은 매우 제한적이고 민감 정보가 빠져나간 증거는 없다고 밝혔어요. 에너지부는 조사 중이라고 했고, 로이터가 검토한 자료에는 NASA 계정 정보와 이메일 파일이 탈취된 정황이 있었어요. 다만 공격자는 밝혀지지 않았고 전체 피해 규모도 아직 집계되지 않았어요. 원문(폴리티코)은 이 환경에서 열리지 않아 로이터를 인용한 AI타임스 보도와 Techmeme 헤드라인 기준이에요.
