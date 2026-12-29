---
title: "앤트로픽, 클로드 기기 검사 코드 삭제…\"필요보다 넓었다\""
date: 2026-12-29T12:00:00+09:00
category: safety
post: 2026-12-29-1200-claude-desktop-device-check-roundup
sources:
  - name: Claude Help Center — Removing a fraud prevention test from Claude
    url: https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
    published: 2026-12-29T01:10:40+00:00
  - name: X (@addyosmani)
    url: https://x.com/addyosmani/status/2137717905844519226
    published: 2026-12-29T01:10:40+00:00
  - name: Techmeme
    url: https://www.techmeme.com/261228/p23#a261228p23
    published: 2026-12-29T01:41:52+00:00
tweet:
  author: Addy Osmani
  handle: addyosmani
  text: "An update on the anti-fraud device check we tested in the Claude Desktop app: https://t.co/L3ZIcgxW8K pic.twitter.com/29LkSMISnM"
  url: https://x.com/addyosmani/status/2137717905844519226
---

앤트로픽(Anthropic)이 클로드 데스크톱(Claude Desktop)에 넣었던 '사기 방지 시험' 코드를 앱에서 아예 지우고, 모은 정보도 삭제한다고 고객센터 공지로 밝혔어요. 지금까지는 "시험을 껐다"는 해명뿐이었는데, 이번엔 무엇을 모았는지 목록을 처음 내놓고 잘못도 인정했어요. 공지는 이 코드가 "시험에 필요한 것보다 넓었고", 실제로 모으지 않은 데이터까지 접근할 수 있게 만들 수 있었다고 썼어요.

**무엇을 모았대?**

공지에 따르면 시험은 12월 15일부터 27일까지 무료·프로·맥스·울트라 개인 요금제 계정 중 10% 미만에서 돌았어요. 팀·엔터프라이즈·API 계정과 터미널용 클로드 코드(Claude Code)에선 돌지 않았고요. 모은 건 기계 ID·하드웨어 일련번호·보안 칩(TPM) 공개키 같은 기기 식별자(컴퓨터에서 해시로 바꿔 전송), 프로세서·메모리·그래픽카드 같은 하드웨어 정보, 디스크 암호화·백신 상태, VPN·프록시 사용 여부, 시간대·언어·국가, 원격 접속이나 회사·학교 관리 기기인지, 기기를 위장하는 도구가 있는지 등이에요. 대화·문서·입력한 내용은 읽지 않았다고 했어요.

새로 드러난 사실도 있어요. iOS·안드로이드 앱에도 비슷한 시험과 관련된 코드가 들어 있었고, 이것도 꺼서 수집을 멈췄으며 다음 앱 업데이트에서 코드를 뺀다고 했어요. 앤트로픽은 최근 가짜 계정을 대량으로 만들어 차단된 사람이나 지원하지 않는 지역에 되파는 일이 급증해 시험을 했다고 설명했어요.

**어디까지 믿어도 돼?**

목록은 앤트로픽 자체 설명이에요. 앞서 X 이용자가 키보드·마우스 활동까지 136개 항목을 모은다고 주장했는데(카드: 2026-12-29-0300-claude-umber-finch-136-fields), 공지 목록엔 그런 항목이 없어요. 컴퓨터에 '엄버 핀치(Umber Finch)' 파일이 있다고 수집이 된 건 아니라고도 밝혔어요. 앤트로픽은 앞으로 비슷한 시험을 할 땐 더 투명하게 알리겠다고 했어요.
