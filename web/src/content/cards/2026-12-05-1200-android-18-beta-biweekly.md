---
title: "안드로이드 18 첫 베타, 17보다 두 달 빨리…2주마다 갱신"
date: 2026-12-05T12:00:00+09:00
category: tech
sources:
  - name: X (@mishaalrahman) — 미샬 라만
    url: https://x.com/mishaalrahman/status/2128968872909062437
    published: 2026-12-04T21:45:08+00:00
  - name: X (@ssamat) — 사미르 사마트 구글 안드로이드 생태계 사장
    url: https://x.com/ssamat/status/2128987744303034634
    published: 2026-12-04T23:00:07+00:00
  - name: 9to5Google — Android 18 Beta 1 rolling out to Pixel
    url: https://9to5google.com/2026/12/04/android-18-beta-1-pixel/
    published: 2026-12-04T20:00:00+00:00
  - name: Techmeme
    url: https://www.techmeme.com/261204/p47#a261204p47
    published: 2026-12-05T02:06:04+00:00
tweet:
  author: Sameer Samat
  handle: ssamat
  text: "Android 18 Beta 1 is out! Over the past year, we’ve moved away from one big annual drop toward continuous improvements across quarterly updates. With Android 18, we’re shifting to a biweekly Beta update cycle so developers get regular, early access ahead of our Platform… pic.twitter.com/rVS1Wyh86Y"
  url: https://x.com/ssamat/status/2128987744303034634
---

구글이 12월 4일 안드로이드 18 첫 베타를 픽셀 7~11 시리즈에 내놨어요. 안드로이드 17 첫 베타가 2월에 나왔으니 두 달가량 앞당긴 것. 더 큰 변화는 배포 방식인데요. 예전엔 기능을 모아 한 달에 한 번 큰 베타를 냈다면, 이번에는 새 기능·API·안정성 수정이 내부 검증을 통과하는 대로 2주 간격으로 내보내요.

사미르 사마트(Sameer Samat) 구글 안드로이드 생태계 사장은 지난 1년 동안 1년에 한 번 크게 내던 방식에서 분기 업데이트로 옮겨 왔고, 2주 베타는 개발자가 더 일찍 써 보게 하려는 것이라고 설명했어요. 9to5구글에 따르면 앱 개발자가 쓸 최종 API가 정해지는 '플랫폼 안정화'는 2월이 목표이고, 몇 달 시험한 뒤 정식판이 나와요. 그 뒤로는 분기마다 업데이트하되, 앱이 깨질 수 있는 동작 변경은 2분기 업데이트에만 넣기로 했어요.

첫 베타의 눈에 띄는 변화는 메모리 관리예요. 백그라운드 서비스마다 '느슨한 메모리 한도'를 두고, 한도를 넘으면 앱을 바로 꺼 버리는 대신 오래 안 쓴 메모리를 비우거나 압축(zRAM)해 버티게 했어요. 이미지 처리 라이브러리를 메모리 안전성이 높은 러스트(Rust)로 만든 PNG 코덱으로 바꾸는 보안 변화도 들어갔어요. 다만 첫 베타는 SDK 빌드 도구 오류, 마이크로소프트 팀즈 첫 화면 멈춤 같은 알려진 문제가 있어 일반 사용자용은 아니에요.
