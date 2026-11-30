"""발행 시각 — 글을 KST 0·3·6·9·12·15·18·21시 정각에 사이트에 보이게 한다 (WRITING.md 1절 0·8단계).

예약 작업은 정각 35분 전에 시작해 글을 다 쓴 뒤, 발행 시각 1분 전(xx:59)까지 기다렸다가 푸시한다.
GitHub Pages 배포가 30~45초 걸리므로 그때 푸시하면 정각 무렵 사이트에 보인다 (사용자 선택 2026-11-30).

    python3 collector/slot.py               # 이번 실행의 발행 시각을 정한다 (실행을 시작할 때 한 번)
    python3 collector/slot.py --wait <시각>  # 그 발행 시각 1분 전까지 기다린다 (푸시 직전)

- 발행 시각은 지금 다음에 오는 3의 배수 정각이다. 그 정각이 45분보다 멀면 예약 실행이 아니라 손으로 돌린 실행이므로
  지금 시각(분 단위)을 발행 시각으로 쓰고 기다리지 않는다.
- --wait은 한 번에 최대 100초만 기다린다(클라우드 Bash 명령의 기본 시간 제한 2분). "남음"이 나오면 같은 명령을 다시 실행한다.
  이미 지났으면 바로 "푸시"를 내고 끝난다.
"""
import sys
import time
from datetime import datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))
INTERVAL_HOURS = 3
SCHEDULED_WITHIN = timedelta(minutes=45)  # 예약 작업은 정각 35분 전에 시작한다
PUSH_BEFORE = timedelta(minutes=1)        # Pages 배포 시간만큼 먼저 푸시한다
MAX_WAIT = timedelta(seconds=100)


def publish_time(now: datetime) -> datetime:
    top = now.replace(minute=0, second=0, microsecond=0)
    hour = (top.hour // INTERVAL_HOURS + 1) * INTERVAL_HOURS
    slot = top.replace(hour=0) + timedelta(hours=hour)
    if slot - now > SCHEDULED_WITHIN:
        return now.replace(second=0, microsecond=0)
    return slot


def wait(slot: datetime) -> None:
    remaining = slot - PUSH_BEFORE - datetime.now(KST)
    if remaining > timedelta(0):
        time.sleep(min(remaining, MAX_WAIT).total_seconds())
    remaining = slot - PUSH_BEFORE - datetime.now(KST)
    if remaining > timedelta(0):
        print(f"남음 {int(remaining.total_seconds() // 60)}분 {int(remaining.total_seconds() % 60)}초 — 같은 명령을 다시 실행")
    else:
        print("푸시")


def main() -> None:
    if len(sys.argv) >= 3 and sys.argv[1] == "--wait":
        wait(datetime.fromisoformat(sys.argv[2]))
        return
    slot = publish_time(datetime.now(KST))
    print(f"발행 시각: {slot.isoformat()}")
    print(f"파일 이름 앞부분: {slot:%Y-%m-%d-%H%M}")


if __name__ == "__main__":
    main()
