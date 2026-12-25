---
title: "1년 숨은 리눅스 백도어, AI는 바로 찾았다"
date: 2026-12-26T06:00:00+09:00
category: tech
sources:
  - name: "Matthew Garrett's Blog — Anacron was backdoored, what now"
    url: https://codon.org.uk/~mjg59/blog/p/anacron-was-backdoored-what-now/
    published: 2026-12-24
  - name: The Hacker News — Google Uncovers Linux Backdoor Hidden in Anacron Package Shipped with Ubuntu and Debian
    url: https://thehackernews.com/2026/12/google-uncovers-linux-backdoor-hidden.html
  - name: Linuxiac — Year-Old Backdoor Discovered in Anacron Packages Shipped by Debian, Ubuntu
    url: https://linuxiac.com/year-old-backdoor-discovered-in-anacron-packages-shipped-by-debian-ubuntu/
  - name: Techmeme (BleepingComputer 헤드라인)
    url: https://www.techmeme.com/261225/p12#a261225p12
  - name: X (@eddleman)
    url: https://x.com/eddleman/status/2136525288343281892
---

리눅스의 예약 작업 도구 애너크론(anacron)에 심긴 백도어가 1년 동안 아무도 모른 채 데비안·우분투에 실려 있었다는 사실이 12월 24일 공개됐어요. 사람 검토는 통과했던 이 코드를, 리눅스 보안 개발자 매슈 개릿(Matthew Garrett)이 중간급 AI 모델에 넣자 "곧바로" 수상하다고 짚었다고 밝혀 화제가 됐어요.

**무슨 일이었어?**

애너크론은 컴퓨터가 꺼져 있어서 놓친 정기 작업을 나중에 대신 돌려 주는 작은 도구예요. 구글 보안 연구원 찰리 섀츨린(Charlie Schaezlein)이 데비안 패키지를 감사하다 2.3-46~2.3-53 버전에서 백도어를 찾아 보안 메일링 리스트에 알렸어요. 2025년 12월 16일, 스스로 버그를 신고했던 사람이 그 버그를 고친다며 '파일 해시 검사' 기능을 넣었는데, 그 안에 특정 4KB 파일을 관리자(root) 권한으로 실행하는 코드가 숨어 있었다고. 공격자 파일을 알아보는 해시값은 평범한 오류 메시지 속 예시처럼 꾸며져 있었고, 실행 기록은 로그에서 가려졌어요. 데비안 테스트·불안정 버전과 우분투 26.10에 들어갔고, 26.10 데스크톱에는 기본으로 깔려 있었어요. 데비안은 문제 코드를 되돌린 2.3-53.1을 냈고, 우분투도 12월 25일 고쳤어요(CVE-2026-159651).

**2024년 XZ 사건과는 뭐가 달라?**

2024년 압축 도구 XZ 백도어는 공격자가 몇 년 동안 신뢰를 쌓아 관리자 자리를 얻은 사건이었어요. 개릿은 이번엔 그런 사회공학의 흔적이 없고, 코드는 다른 사람의 검토까지 거쳤다고 짚었어요. 그래서 "기여자가 먼저 신뢰를 쌓게 하자", "서명을 늘리자" 같은 XZ 이후의 처방이 통하지 않는다는 것. 대신 그는 패치를 중간급 LLM에 넣자 곧바로 수상하다고 짚었고, 같은 회사의 가장 낮은 등급 모델은 소스 코드 없이 실행 파일만 보고도 백도어를 찾았다고 밝혔어요. 소스가 공개되지 않은 소프트웨어의 백도어도 공개 소프트웨어만큼 쉽게 찾을 수 있는 지점에 왔을 수 있다는 게 그의 판단이에요.

**어디까지 믿어도 돼?**

개릿의 AI 시험은 이미 백도어가 있다고 알려진 뒤 그 패치 하나를 넣어 본 것이고, 어떤 모델이었는지는 고용주 사정으로 밝히지 않았어요. 그도 무료 소프트웨어를 지키려 독점 AI 모델에 기대는 게 맞는지는 아직 답을 모르겠다고 했어요. 실제로 쓰려던 공격 파일이 무엇인지, 악용된 적이 있는지도 아직 밝혀지지 않았어요.
