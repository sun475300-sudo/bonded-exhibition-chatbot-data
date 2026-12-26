# 보세전시장 민원응대 챗봇

법령과 관세청 자료를 바탕으로 보세전시장 관련 질문에 답변하는 Python/Flask 챗봇입니다.

**저장소 상태 (2026-12-26):** 이 저장소는 이전 버전입니다. 새 개발은 [bosebot](https://github.com/sun475300-sudo/bosebot)에서 진행합니다.

아래 기능·수치와 '최신' 표현은 작성 당시의 기록입니다. 현재 법령과 운영 상태는 별도로 확인하세요. 답변은 참고용이며 최종 판단은 관할 세관 또는 관세청에 확인해야 합니다.

**검증 상태:** 2026-12-26 main CI #110에서 Python 3.11 테스트 2,444개 통과, 1개 실패를 확인했습니다. 원인을 별도 브랜치에서 검증 중이며 전체 통과를 보장하지 않습니다.

## 처음 살펴보기
- [빠른 시작](#빠른-시작): 설치와 시뮬레이터 예시입니다. 이번 확인에서 실행 절차는 재검증하지 않았습니다.
- [QUICKSTART.md](QUICKSTART.md): 선택적인 LLM 대체 응답과 벡터 검색 가이드입니다.
- [DEPLOYMENT.md](DEPLOYMENT.md): 배포 안내입니다. 운영 전 설정과 데이터 백업을 확인하세요.
- [인수인계](docs/handover-claude-code.md): 최근 변경과 남은 작업을 살펴봅니다.
- 주요 경로: [src/](src/)는 코드, [data/](data/)는 자료, [config/](config/)는 설정, [tests/](tests/)는 테스트, [docs/](docs/)는 문서입니다.

---

## 과거 업데이트 기록
- **최신 고시 반영**: 「보세전시장 운영에 관한 고시(관세청고시 제2026-15호, 2026. 3. 24. 시행)」 완벽 반영
- **신설 조문 추가**: 제22조의2(요건면제 물품의 처리) 등 최신 개정 사항 데이터화 완료
- **자동화 스케줄링**: 매일 자정 국가법령정보센터 모니터링 및 데이터 자동 갱신 기능 활성화

---

## 과거 기록의 주요 수치

| 항목 | 수치 |
|------|------|
| FAQ | 60개 (v4.2.0 Premium) |
| 질문 카테고리 | 10개 |
| 법령 근거 | 관세법, 시행령, 고시(2026-15호) 등 |
| 테스트 | 2,100개 이상 (과거 기록; 최근 결과는 위 검증 상태 참조) |
| 업데이트 주기 | 매일 자동 갱신 (Cron 설정 완료) |

---

## 핵심 기능

| 기능 | 설명 |
|------|------|
| **법령 기반 매칭** | 관세법 및 최신 고시 조항을 직접 인용하여 답변의 신뢰도 확보 |
| **하이브리드 매칭** | 키워드 스코어 → TF-IDF → BM25 폴백 3단계 매칭으로 정확도 극대화 |
| **최신성 유지** | 국가법령정보센터 실시간 모니터링을 통한 데이터 자동 업데이트 |
| **전문 페르소나** | 법적 근거와 면책 공고를 포함한 전문가 스타일의 답변 생성 |
| **일상 대화 대응** | 기본적인 인사말 및 챗봇 안내 등 Small Talk 기능 강화 |

---

## 시스템 아키텍처

```mermaid
flowchart TB
    A["사용자 질문"] --> SC["오타 교정 + 동의어 해석"]
    SC --> B["웹 UI / Flask API"]
    B --> S{"세션 확인"}
    S -->|신규| C["질문 의도 분류기<br/>(법령 카테고리 우선순위)"]
    C --> D["FAQ 매칭<br/>(최신 고시 데이터셋)"]
    D --> F["답변 생성기<br/>(결론→설명→근거→면책)"]
    F --> G["구조화된 답변 출력"]
    
    subgraph Update["자동 업데이트 시스템"]
        L["국가법령정보센터"] --> M["변경 감지 엔진"]
        M --> N["FAQ 자동 갱신"]
        N --> D
    end

    style A fill:#1565C0,color:#fff,stroke:none
    style D fill:#E65100,color:#fff,stroke:none
    style F fill:#4A148C,color:#fff,stroke:none
    style Update fill:#f9f9f9,stroke:#333,stroke-dasharray: 5 5
```

---

## 빠른 시작

### 설치
```bash
git clone https://github.com/sun475300-sudo/bonded-exhibition-chatbot-data.git
cd bonded-exhibition-chatbot-data
pip install -r requirements.txt
```

### 시뮬레이터 실행
```bash
# 특정 질문 테스트
python3 simulator.py -q "요건면제 물품은 어떻게 처리하나요?"

# 대화형 모드
python3 simulator.py
```

---

## 📂 프로젝트 구조

```
bonded-exhibition-chatbot-data/
├── config/
│   ├── system_prompt.txt          # 법령 중심 시스템 프롬프트
│   └── chatbot_config.json        # 챗봇 페르소나 및 카테고리 설정
├── data/
│   ├── faq.json                   # 최신 법령 반영 FAQ (v4.2.0)
│   ├── legal_references.json      # 법령 근거 데이터
│   └── escalation_rules.json      # 에스컬레이션 규칙
├── src/
│   ├── chatbot.py                 # 유연한 매칭 로직 (Threshold 조정 완료)
│   ├── similarity.py              # TF-IDF 유사도 엔진
│   └── scheduler.py               # 매일 자동 업데이트 스크립트
└── simulator.py                   # 답변 품질 검증 시뮬레이터
```

---

## ⚖️ 법적 고지
본 챗봇의 답변은 일반적인 안내용 설명이며, 구체적인 사실관계에 따라 결론이 달라질 수 있습니다. 최종적인 법적 판단이나 처리는 반드시 관할 세관 또는 관세청 담당 부서를 통해 확인하시기 바랍니다.
