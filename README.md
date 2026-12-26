# 보세전시장 챗봇 (이전 버전)

**한국어** | [English](README.en.md)

> **새 버전은 [bonded-exhibition-chatbot](https://github.com/sun475300-sudo/bonded-exhibition-chatbot)에 있습니다.** 챗봇을 쓰거나 고치려면 그쪽으로 가 주세요. 이 저장소는 예전 기록을 보려고 남겨 두었습니다.

![이 저장소에서 bonded-exhibition-chatbot으로 옮겼습니다](docs/images/moved-ko.svg)

## 무엇을 하던 프로그램인가요?

해외 물건을 전시하는 **보세전시장**에 대해 물어보면, 관련 법령을 근거로 답해 주는 챗봇입니다.

![보세전시장 흐름](docs/images/bonded-hall-ko.svg)

보세전시장은 해외 물건을 **수입 세금을 내기 전 상태로 전시할 수 있게 세관이 허가한 곳**입니다.

![이전 버전 화면](docs/images/chat.png)

왼쪽에서 자주 묻는 질문을 고르거나, 아래 칸에 직접 질문을 적으면 답이 나옵니다.

## 이전 버전을 실행해 보고 싶다면

Python이 설치되어 있어야 합니다. 자동 검사는 Python 3.10과 3.11에서 합니다.

```bash
git clone https://github.com/sun475300-sudo/bonded-exhibition-chatbot-data.git
cd bonded-exhibition-chatbot-data
pip install -r requirements.txt
python web_server.py
```

브라우저에서 `http://localhost:5000`을 엽니다. 화면 없이 답만 보려면 아래처럼 입력합니다.

```bash
python simulator.py -q "보세전시장이 무엇인가요?"
```

## 폴더 안내

| 폴더 | 내용 |
|---|---|
| `src/` | 답을 찾고 만드는 코드 |
| `data/` | 질문과 답, 법령 근거 |
| `web/` | 브라우저 화면 |
| `tests/` | 자동 시험 |
| `docs/` | 사용법과 예전 문서 ([예전 README](docs/README_2026-12.md)) |

## 주의할 점

답변은 참고용이며 법적 효력이 없습니다. 이 저장소의 법령 내용은 더 이상 갱신하지 않으므로, 실제 업무는 관할 세관이나 관세청에 확인해 주세요.
