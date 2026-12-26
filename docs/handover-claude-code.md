# Claude Code 인수인계 — 2026-12-24
**2026-12-26 확인:** 아래는 12월 24일 작성 당시 기록입니다. [PR #45](https://github.com/sun475300-sudo/bonded-exhibition-chatbot-data/pull/45)는 main에 병합되었고 현재 열린 PR은 없습니다.

main 병합 커밋의 CI에서 Python 3.10·3.11 테스트와 Docker 빌드는 성공했지만 E2E·통합·성능 작업은 건너뛰었습니다. Node 20 액션 사용 중단 경고가 있습니다.

클라우드 작업 공간에서 하던 일을 개발 PC의 Claude Code가 이어받기 위한 문서다. 끝낸 일은 "이어서 할 일"에서 지우고, 모두 끝나면 이 파일도 지운다.

## 현재 상태

- 브랜치 `integrate/resume-20261224`, [PR 45](https://github.com/sun475300-sudo/bonded-exhibition-chatbot-data/pull/45)(초안). `main`은 바꾸지 않았다.
- `main`의 GitHub 검사가 실패하던 원인을 고쳤다. #44에서 numpy를 뺀 뒤 시험 2개가 맞지 않았고, 이것을 고치자 드러난 Docker 상태 확인의 주소도 틀려 있었다.
- 임베딩 모델을 내려받지 못해도 답변은 계속된다. 이때 벡터 검색은 서버를 다시 시작할 때까지 꺼진다.

## 이어서 할 일

위에서부터 중요한 순서다.

1. **병합(사용자 확인 필요).** 검사가 모두 통과한 것을 보고 PR 45를 `main`에 병합한다.
2. **어느 챗봇을 이어 갈지 정하기(사용자 확인 필요).** 같은 챗봇의 더 새로운 버전이 [bonded-exhibition-chatbot](https://github.com/sun475300-sudo/bonded-exhibition-chatbot)에 있다. 새 서버와 FAQ 5개가 그쪽에만 있으므로, 앞으로는 bonded-exhibition-chatbot에서 개발하고 이 저장소는 1번까지만 하고 멈추는 것을 제안한다.
3. **오래된 PR 11개 정리(사용자 확인 필요).** 4월에 만든 23~32와 43이 열려 있다.
   - 23~31: 같은 작업의 이전 시도다. [4월 분석](PR_REDUNDANCY_MATRIX_2026-04-26.md)도 닫기를 권했다.
   - 32: 개인정보와 SQL 탐지 수정은 이미 `main`에 들어 있다. 남은 것은 법령 자료를 자동으로 다시 읽는 기능뿐이고 `main`과 충돌한다.
   - 43: 아직 쓰는 곳이 없는 시험용 코드다.

## 주의할 점

- 서버의 상태 확인 주소는 `/api/health`다. `/health`는 없다.
- 시험을 돌리면 `data/`, `logs/`, `backups/`의 파일이 바뀐다. 커밋하지 않는다.

## 시험

```powershell
pip install -r requirements.txt
python -m pytest -q
```

처음 실행할 때 임베딩 모델을 내려받는다. 인터넷에 연결되어 있지 않으면 실제 모델이 필요한 시험 10개가 실패한다.
