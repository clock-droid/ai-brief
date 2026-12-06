---
title: "서명 도구 미니사인 2.0, \"AI 모델에도 버틸\" 양자내성 서명 기본"
date: 2026-12-07T06:00:00+09:00
category: tech
post: 2026-11-27-1313-ai-lab-crypto-rumor-roundup
sources:
  - name: GitHub — jedisct1/minisign 2.0.0 릴리스 노트
    url: https://github.com/jedisct1/minisign/releases
    published: 2026-12-05
  - name: GeekNews — Minisign 2 출시, 양자내성 SLH-DSA 서명 지원
    url: https://news.hada.io/topic?id=38481
    published: 2026-12-06T18:37:58+00:00
  - name: NIST — FIPS 205 Stateless Hash-Based Digital Signature Standard (배경)
    url: https://csrc.nist.gov/pubs/fips/205/final
---

파일 서명 도구 미니사인(Minisign)이 12월 5일 2.0을 내고, 새로 만드는 키를 Ed25519 타원곡선 대신 양자내성 서명 SLH-DSA로 바꿨어요. 개발자 프랑크 드니(Frank Denis)는 릴리스 노트에 SLH-DSA가 "크고 나쁜 양자컴퓨터와 크고 나쁜 AI 모델에도 안전할 것으로 예상된다"고 적었어요. 미니사인은 오픈소스 프로그램 배포 파일이 진짜인지 확인하는 데 널리 쓰이는 작은 도구예요.

SLH-DSA는 미국 표준기술연구소(NIST)가 2024년 FIPS 205로 표준화한 해시 기반 서명이에요. 타원곡선이나 격자 같은 수학 문제가 아니라 해시 함수의 안전성에만 기대는 보수적인 방식이라, 최근 AI 연구소들이 약점을 찾았다고 밝힌 '일부 암호'가 무엇이든 영향을 덜 받는다는 게 장점이에요. 대신 서명이 커요. 이번 판은 새 키(`minisign2.pub`)와 서명 파일(`.minisig2`)을 따로 두고, 옛 Ed25519 키도 계속 쓸 수 있게 했어요. 0.12 이하 버전은 새 서명을 검증하지 못해서, 받는 쪽이 아직 업그레이드하지 않았으면 Ed25519를 계속 쓰라고 했어요.

같은 주 OpenSSH가 기본 키를 Ed25519에서 P-384로 바꾸고 렛츠인크립트가 양자내성 인증서 일정을 당긴 데 이어, 서명 도구까지 256비트 곡선에서 물러난 셈이에요. 다만 릴리스 노트는 Ed25519가 약해졌다고 말하지는 않았어요.
