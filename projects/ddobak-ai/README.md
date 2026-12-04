# 또박또박 — 읽기 보조 멀티모달 AI 추론 서버 (해커톤 우수상)

> 하나금융×SKT FLY AI 해커톤 (2026 TECH4GOOD HACKATHON 6조, 2026.07) — **우수상**  
> **원본 팀 리포지토리:** [AI (Inference Server)](https://github.com/Tech4Good-Team6-Jude/AI) · [BE (Spring Boot)](https://github.com/Tech4Good-Team6-Jude/BE) · [FE (Expo React Native)](https://github.com/Tech4Good-Team6-Jude/FE)

---

## 1. 서비스 전체 아키텍처와 본인 역할

읽기 어려움을 겪는 초·중학생이 교재 사진을 찍으면 텍스트를 추출해 쉬운 문장·유사 연습 문장을 만들어 주고, 소리내어 읽기 채점과 보호자 주간 리포트까지 제공하는 학습 서비스 **"또박또박"**입니다.

```text
[FE: Expo Router App]  (/child/library/capture → analysis → practice → game → /parent_report)
         │  REST /api/v1
         ▼
[BE: Spring Boot Service Server]  (H2 DB, 도서관·학습 세션·리포트·파일 업로드 관리)
         │  HTTP /internal/v1  (inference.provider = mock | http)
         ▼
[AI: FastAPI Inference Server]    (PROVIDER = mock | real — 이 폴더에 핵심 코드 정리)
   ├── POST /internal/v1/ocr               EasyOCR (한·영 교재 이미지 텍스트·신뢰도 추출)  ◀ 본인 담당
   ├── POST /internal/v1/text/similar      Gemini API (구조·핵심어 유지 유사 연습 문장 생성) ◀ 본인 담당
   ├── POST /internal/v1/text/simplify     Gemini API (쉬운 문장 변환)
   ├── POST /internal/v1/speech/synthesize edge-tts (음성 합성 + 단어별 타이밍)
   ├── POST /internal/v1/speech/transcribe faster-whisper (음성 인식)
   └── POST /internal/v1/reading/evaluate  faster-whisper + difflib 단어 정렬 발음 채점
```

- **본인 담당 역할:** FastAPI AI 추론 서버의 **OCR 모듈(`POST /internal/v1/ocr`, EasyOCR)** 및 **Gemini API 기반 유사 문장 생성(`POST /internal/v1/text/similar`)** 기능 구현·백엔드 연동

---

## 2. 핵심 설계 결정 및 성과

- **추론 서버 분리 및 `mock/real` 추상화 병렬 개발:** 무거운 AI 모델 연산을 Spring Boot 메인 백엔드와 분리하고 `Provider` 프로토콜(`PROVIDER=mock/real`)로 추상화해, 모델 로딩 대기 없이 BE·FE 팀과 1박 2일 동안 병렬로 연동 개발.
- **프롬프트 출력 규칙 고정으로 안정적 파싱:** Gemini API 호출 시 번호·기호·설명을 배제하고 문장만 줄바꿈으로 출력하도록 시스템 프롬프트를 고정해, 복잡한 후처리 없이 안정적인 줄 단위 파싱 구현.
- **성과:** 제한된 해커톤 시간(1박 2일) 내 `촬영(OCR) → 문장 단순화·유사 문장 생성 → TTS/STT → 읽기 채점` End-to-End 파이프라인을 완성해 **우수상** 수상.

*(참고: 이 서비스의 모든 기능은 읽기 학습을 돕는 접근성 보조 도구이며, 의학적 난독증 진단이나 치료를 대체하지 않습니다.)*

---

## 3. 이 폴더에 선별된 핵심 구조 (`Tech4Good-Team6-Jude/AI`)

빌드 산출물(`*.egg-info/`)과 단발성 스크립트를 제외하고 실제 추론 서버 핵심 코드만 정리했습니다.

- `app/api/routes/` — OCR(`ocr.py`), 텍스트(`text.py`), 음성(`speech.py`), 읽기 채점(`reading.py`), 학습 문항(`training.py`) 엔드포인트
- `app/providers/` — `base.py` 계약, `mock.py` 고정 응답, `real.py` 실제 어댑터 및 `clients/`(EasyOCR·Gemini·edge-tts·faster-whisper)
- `app/pipelines/reading_pipeline.py` — STT → 단어 정렬(`difflib`) → 채점 통합 파이프라인
- `app/prompts/`, `app/schemas/`, `app/services/`, `app/core/`, `tests/`, `Dockerfile`, `Makefile`, `pyproject.toml`
