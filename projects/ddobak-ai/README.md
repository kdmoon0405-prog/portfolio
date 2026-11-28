# 또박또박 — 읽기 보조 AI 추론 서버 (해커톤 우수상)

> 하나금융×SKT FLY AI 해커톤 (2026 TECH4GOOD HACKATHON 6조, 2026.07) — **우수상**  
> **원본 리포지토리:** [AI](https://github.com/Tech4Good-Team6-Jude/AI) · [BE](https://github.com/Tech4Good-Team6-Jude/BE) · [FE](https://github.com/Tech4Good-Team6-Jude/FE)

---

## 1. 프로젝트 개요 및 본인 역할
읽기 어려움을 겪는 초·중학생을 위해 교재 사진에서 텍스트를 추출하고, 쉬운 문장 및 연습용 유사 문장을 생성해 음성 읽기 채점까지 지원하는 학습 서비스 "또박또박"의 AI 추론 전용 FastAPI 서버입니다.
- **담당 역할:** OCR 모듈(`/internal/v1/ocr`, EasyOCR) 및 Gemini API 기반 유사 문장 생성 기능·API 연동

## 2. 핵심 설계 및 성과
- **서비스 분리 및 병렬 개발:** 무거운 AI 추론 연산을 Spring Boot 메인 백엔드와 분리하고 `PROVIDER=mock/real` 추상화 패턴을 적용해 BE·FE 팀과 대기 없이 병렬 개발.
- **후처리 단순화:** Gemini 프롬프트에 출력 규칙(번호·기호·설명 금지, 문장만 줄바꿈)을 명시해 줄 단위 파싱으로 안정적인 응답 처리 구현.
- **성과:** 1박 2일 내 OCR → 유사 문장 생성 → TTS/STT(`edge-tts`, `faster-whisper`) → 읽기 채점 End-to-End 파이프라인 완성 및 **우수상** 수상.

## 3. 이 폴더에 선별된 핵심 구조
빌드 산출물 찌꺼기(`ddobak_inference_server.egg-info/`)와 단발성 테스트 스크립트(`scripts/`)를 제외하고 핵심 서버 코드만 정리했습니다.
- `app/` — FastAPI 엔드포인트(`api/`), 추론 파이프라인(`pipelines/`), 프롬프트(`prompts/`), `mock/real` 프로바이더(`providers/`), 서비스 로직(`services/`)
- `tests/`, `Dockerfile`, `Makefile`, `pyproject.toml`, `.env.example`
