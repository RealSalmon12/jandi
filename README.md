# 잔디 자동 채우기

GitHub Actions가 매일 밤(한국시간 22:37 무렵) 알아서 돌면서 랜덤한 개수의 커밋을 만들어 잔디를 채워요. 컴퓨터를 켜 둘 필요가 없어서 태블릿만으로 설정할 수 있어요.

## 동작 방식

- 매일 하루 커밋 수를 `MIN_COMMITS`~`MAX_COMMITS` 사이에서 랜덤으로 뽑아요 (기본 1~6개).
- 기본은 하루도 안 쉬고 매일 커밋해요. `SKIP_CHANCE`를 넣으면 그 확률로 가끔 쉬게 할 수 있어요.
- 커밋 시각도 그날 0시부터 실행 시점 사이에서 랜덤으로 흩어 놓아요.
- 커밋은 `activity.log` 파일에 한 줄씩 추가하는 방식이에요.

## 파일 구성

```
.github/workflows/jandi.yml   매일 실행되는 워크플로
scripts/fill.py               랜덤 커밋을 만드는 스크립트
```

## 설정 방법 (태블릿 브라우저로 가능)

1. **새 저장소 만들기**: github.com에서 New repository. 이름은 아무거나 (예: `jandi`). Public을 추천해요 (Private이면 아래 5번 설정이 필요해요). "Add a README file"을 체크해서 만들어요.
2. **파일 올리기**: 저장소에서 `Add file > Create new file`.
   - 파일 이름 칸에 `scripts/fill.py` 를 입력하고 `fill.py` 내용을 붙여넣은 뒤 Commit.
   - 다시 `Create new file`, 이름 `.github/workflows/jandi.yml`, `jandi.yml` 내용 붙여넣고 Commit.
3. **권한 확인**: `Settings > Actions > General` 맨 아래 "Workflow permissions"를 **Read and write permissions**로 바꾸고 Save.
4. **첫 실행 테스트**: `Actions` 탭 > 왼쪽 "잔디 채우기" > `Run workflow` 버튼. 초록 체크가 뜨고 `activity.log`에 커밋이 생기면 성공이에요. 잔디에 반영되는 데는 몇 분 걸릴 수 있어요.
5. **(Private 저장소일 때만)** 내 프로필 페이지의 잔디 위 `Contribution settings`에서 **Private contributions**를 켜야 잔디에 보여요.

이후로는 매일 자동으로 돌아요.

## 설정 바꾸기 (선택)

`Settings > Secrets and variables > Actions > Variables` 탭에서 `New repository variable`로 추가하면 돼요. 안 넣으면 기본값을 써요.

| 변수 | 의미 | 기본값 |
|---|---|---|
| `MIN_COMMITS` | 하루 최소 커밋 수 | 1 |
| `MAX_COMMITS` | 하루 최대 커밋 수 | 6 |
| `SKIP_CHANCE` | 하루를 통째로 쉴 확률 (%) | 0 |
| `WEEKEND_SKIP_CHANCE` | 주말에 쉴 확률 (%) | SKIP_CHANCE와 같음 |
| `GIT_EMAIL` | 커밋 작성자 이메일 | 내 GitHub noreply 주소 (자동) |
| `GIT_NAME` | 커밋 작성자 이름 | 저장소 주인 아이디 |

실행 시각을 바꾸려면 `jandi.yml`의 `cron: "37 13 * * *"` 를 고치면 돼요. 시간은 UTC 기준이라 한국시간에서 9시간을 빼야 해요.

## 알아 둘 점

- 커밋이 잔디에 잡히려면 작성자 이메일이 내 계정에 연결돼 있어야 해요. 기본값인 noreply 주소는 자동으로 연결돼 있어서 따로 할 건 없어요.
- 포크한 저장소에서는 잔디에 안 잡혀요. 꼭 새로 만든 저장소를 쓰세요.
- GitHub 사정에 따라 예약 실행이 수십 분 늦어지는 날도 있어요.
- 멈추고 싶으면 `Actions` 탭 > "잔디 채우기" > 오른쪽 `...` > `Disable workflow`.
