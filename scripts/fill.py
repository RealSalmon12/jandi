#!/usr/bin/env python3
"""잔디(contribution graph)를 채우기 위해 하루에 랜덤한 개수의 커밋을 만든다.

설정은 환경변수로 받는다 (GitHub 저장소의 Settings > Variables 에서 바꿀 수 있음).
  MIN_COMMITS   하루 최소 커밋 수 (기본 1)
  MAX_COMMITS   하루 최대 커밋 수 (기본 6)
  SKIP_CHANCE   그날을 통째로 쉴 확률, 0~100 퍼센트 (기본 0 = 매일 커밋)
  WEEKEND_SKIP_CHANCE  주말에 쉴 확률 (기본: SKIP_CHANCE 와 같음)
  FORCE         1 이면 쉬는 날 판정을 무시하고 무조건 커밋 (수동 테스트용)
  DRY_RUN       1 이면 실제 커밋 없이 계획만 출력
  LOG_FILE      커밋할 때 기록을 남길 파일 (기본 activity.log)
  TZ_OFFSET_HOURS  날짜 계산에 쓸 시간대 (기본 9 = 한국)
"""

import os
import random
import subprocess
import sys
from datetime import datetime, timedelta, timezone


def env_int(name, default):
    raw = os.environ.get(name, "").strip()
    if raw == "":
        return default
    try:
        return int(raw)
    except ValueError:
        print(f"[경고] {name}={raw!r} 는 숫자가 아니라서 기본값 {default} 사용")
        return default


def main():
    min_c = max(0, env_int("MIN_COMMITS", 1))
    max_c = max(min_c, env_int("MAX_COMMITS", 6))
    skip = min(100, max(0, env_int("SKIP_CHANCE", 0)))
    weekend_skip = min(100, max(0, env_int("WEEKEND_SKIP_CHANCE", skip)))
    force = os.environ.get("FORCE", "") in ("1", "true", "True")
    dry = os.environ.get("DRY_RUN", "") in ("1", "true", "True")
    log_file = os.environ.get("LOG_FILE", "activity.log")
    tz = timezone(timedelta(hours=env_int("TZ_OFFSET_HOURS", 9)))

    now = datetime.now(tz)
    is_weekend = now.weekday() >= 5
    chance = weekend_skip if is_weekend else skip

    print(f"오늘: {now:%Y-%m-%d %a} | 범위 {min_c}~{max_c}개 | 쉴 확률 {chance}%")

    if not force and random.randint(1, 100) <= chance:
        print("오늘은 쉬는 날로 뽑혔어요. 커밋 안 함.")
        return 0

    count = random.randint(min_c, max_c)
    if count == 0:
        print("0개가 뽑혀서 오늘은 커밋 안 함.")
        return 0

    # 커밋 시각을 오늘 하루(지금 시각 이전) 안에서 랜덤하게 흩뿌린다.
    day_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    span = max(60, int((now - day_start).total_seconds()))
    offsets = sorted(random.sample(range(span), min(count, span)))
    times = [day_start + timedelta(seconds=s) for s in offsets]

    print(f"오늘 커밋 {count}개:")
    for t in times:
        print(f"  - {t:%H:%M:%S}")
    if dry:
        print("DRY_RUN 이라 실제 커밋은 안 함.")
        return 0

    for i, t in enumerate(times, 1):
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(f"{t.isoformat()} 잔디 #{i}/{count}\n")
        stamp = t.isoformat()
        env = dict(os.environ, GIT_AUTHOR_DATE=stamp, GIT_COMMITTER_DATE=stamp)
        subprocess.run(["git", "add", log_file], check=True)
        subprocess.run(
            ["git", "commit", "-q", "-m", f"chore: 잔디 {t:%Y-%m-%d} ({i}/{count})"],
            check=True,
            env=env,
        )
    print("커밋 완료.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
