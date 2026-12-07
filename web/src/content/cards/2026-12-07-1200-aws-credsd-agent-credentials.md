---
title: "AWS, AI 에이전트용 자격 증명 데몬 공개…키 대신 만료 세션만"
date: 2026-12-07T12:00:00+09:00
category: agents
sources:
  - name: GitHub — aws/credential-daemon (credsd)
    url: https://github.com/aws/credential-daemon
  - name: GeekNews — AWS, AI 에이전트를 위한 로컬 자격 증명 데몬 공개
    url: https://news.hada.io/topic?id=38502
    published: 2026-12-07T01:00:03+00:00
---

아마존웹서비스(AWS)가 개발자 PC에서 돌아가는 AI 에이전트와 도구에 AWS 접속 권한을 안전하게 나눠 주는 자격 증명 데몬 'credsd'를 오픈소스(아파치 2.0)로 공개했어요. 아직 사전 공개판(preview)이에요.

지금까지 코딩 에이전트가 AWS를 쓰려면 개발자 PC 디스크에 평문으로 저장된 장기 접속 키나 캐시된 세션 토큰을 그대로 읽는 경우가 많았어요. 에이전트가 이 파일을 통째로 가져가면 키가 새는 셈이었던 것. credsd는 장기 키를 맥의 보안 칩(Secure Enclave)이나 TPM 2.0 같은 하드웨어 키 저장소로 봉인해 두고, 요청한 프로세스에는 곧 만료되는 단기 세션만 메모리에서 건네줘요. 기존 AWS CLI·SDK와 SSO(IAM 아이덴티티 센터) 방식을 그대로 쓸 수 있고, 요청마다 어느 프로세스가 받아 갔는지 로컬 기록을 남기며 알려진 에이전트 도구는 따로 표시해요. 설정 변경엔 sudo나 터치 ID 승인이 필요해요.

AWS는 이 프로세스 구분이 "최선 노력" 수준이라, 클라우드 감사 기록(CloudTrail)에서 에이전트와 사람의 행동을 확실히 가르려면 에이전트에 전용 역할을 따로 주라고 권했어요. 명령어·설정·저장 형식은 바뀔 수 있고 윈도우에선 아직 데몬이 돌지 않아요.
