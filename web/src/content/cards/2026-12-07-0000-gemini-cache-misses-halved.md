---
title: "구글 필 슈미드 \"제미나이 캐시 미스 절반으로 줄었다\""
date: 2026-12-07T00:00:00+09:00
category: models
post: 2026-11-29-1914-gemini-4-neon-ten-days
sources:
  - name: X (@_philschmid)
    url: https://x.com/_philschmid/status/2129553696359104561
    published: 2026-12-06T12:29:00+00:00
  - name: X (@SemiAnalysis_) — 네온 캐시 분석 (배경, 이전 카드 2026-12-06-1500-neon-cache-fix-antigravity)
    url: https://x.com/SemiAnalysis_/status/2129380384475349205
    published: 2026-12-06T01:00:20+00:00
tweet:
  author: Philipp Schmid
  handle: _philschmid
  text: "Working hard on caching. Hit rates are already up 10–12%, and global cache misses are now cut roughly in half with more fixes rolling out. Go follow @EmanuelTaropa. He’s a Google Fellow leading Gemini serving and TPU infra, and came back to X for the first tim"
  url: https://x.com/_philschmid/status/2129553696359104561
---

구글 딥마인드(Google DeepMind)의 필립 슈미드(Philipp Schmid)가 제미나이(Gemini) 캐시 적중률이 이미 10~12% 올랐고, 전체 캐시 미스는 대략 절반으로 줄었다고 6일 X에 밝혔어요. 고칠 것이 더 배포되는 중이라고도 했어요.

캐시는 모델이 이미 읽은 입력을 저장해 두고 다시 계산하지 않는 장치예요. 캐시에 없는 입력(캐시 미스)은 처음부터 계산해야 해서 비용이 커지는데요. 같은 날 앞서 세미애널리시스(SemiAnalysis)는 코딩 도구 안티그래비티(Antigravity)에서 제미나이 4 네온의 캐시가 고쳐져 운영비가 크게 줄었지만, API로 부를 때의 적중률은 그대로였다고 분석했어요. 슈미드의 글은 구글 쪽 사람이 직접 '전체(global)' 캐시 미스가 줄었다고 말한 것이에요.

다만 슈미드는 어느 제품·모델 기준인지, '10~12%'가 퍼센트포인트인지는 밝히지 않았어요. API 이용자의 비용이 실제로 줄었는지는 세미애널리시스 같은 외부 측정을 더 봐야 해요. 슈미드는 같은 글에서 제미나이 서빙과 TPU 인프라를 이끄는 구글 펠로 에마누엘 타로파(Emanuel Taropa)를 소개했어요.
