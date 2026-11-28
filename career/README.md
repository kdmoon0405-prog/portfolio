# 취업·인턴 지원용 포트폴리오 (Engineering & Applied AI Track)

실제 문제를 정의하고 **검증 가능한 AI·영상처리 파이프라인과 서비스 시스템**으로 구현한 경험을 엔지니어링 관점에서 정리했습니다.

- **메인 허브로 돌아가기:** [README.md](../README.md)
- **대학원·연구실 지원용 보기:** [research/README.md](../research/README.md)

---

## 1. SoftReel — 광과민성(PSE) 보호 숏폼 영상 검출·보정 파이프라인
- **기간 / 소속:** 2026.07 – 2026.11 | SKT FLY AI Challenger 9기 열정 6팀(L-EOD, 5명)
- **역할:** 검출 엔진(`psecore`)·보정 파이프라인 개발, 검증 코퍼스·부작용 지표 설계
- **코드 & 문서:** [정리 폴더](../projects/softreel/README.md) · [원본 SoftReel](https://github.com/kdmoon0405-prog/SoftReel) · [팀 MVP](https://github.com/SKT-FLY-AI-9-6/gumchulgi)
- **기술 스택:** Python, PyTorch CUDA, OpenCV, FFmpeg, FastAPI, Flutter, Docker, Azure

### 문제 정의
숏폼 영상의 자동 재생 구조상 시청자는 빠른 컷·강한 점멸·적색광 자극에 사전 경고 없이 노출됩니다. 기존 전체 암전·차단 방식은 콘텐츠 몰입을 훼손하므로, **위험 구간과 영역만 선별해 국소 완화하고 안전한 영상은 건드리지 않는 파이프라인**이 필요했습니다.

### 핵심 구현 및 트러블슈팅
- **국제 표준 코드화:** ITU-R BT.1702-3 6축 기준(플래시, 적색광, 공간 패턴, 빠른 컷)과 선형광 변환 기반 검출 엔진 구현.
- **필터 링잉 문제 해결:** 기존 Butterworth `filtfilt` 적용 시 안전한 계단 클립이 링잉으로 인해 위반(0 → 3.1초)으로 악화되는 문제를 실측으로 발견해 **대칭 FIR 필터**로 전환(미래 프레임 4개/0.17초로 실시간성 확보). 로그 영역 조명·디테일 분리로 질감·색감 보존.
- **검증 체계 및 GPU 가속:** 정지 화소 펌핑·경계 헤일로 부작용 지표를 설계하고, 표준 원문 대조를 통해 기존 코퍼스의 정답 라벨 오류(초당 6전환 = 2.875회/s 합법 클립)를 정정. CUDA GPU 보정 경로 및 업로드 워커(정규화 → 검출 → 보정 → 재판정) 구축.

### 정량 성과
- **검출 정확도:** 검증 코퍼스 16편(합성 12·실사 4) 오탐·미검출 0, 빠른 컷 별도 실사 21편 오탐·미탐 0. EA IRIS 교차 검증(합성 20/24, 실제 17/19 일치) 및 Trace RERC ITU 코퍼스 126/138(특이도 98.3%).
- **보정 및 보존 성능:** 실사 209편 재검사에서 187편(89.5%) 적합 전환, 휘도·색 채널 위반 초 100% 제거, 안전 영상 145편 오개입 0%(무개입 168/209편, 80.4%), 색감 보존율 99.6%(Δu'v' 0.0034).
- **처리 속도:** 720p 기준 GPU **8.7 ms/frame** (CPU 94.8 ms 대비 **10.9배 가속**), 1080p GPU 15.5 ms/frame.
- **산출물:** Zenodo 기술 보고서 등재 (`DOI: 10.5281/zenodo.24150972`).

---

## 2. Restoration–Anomaly Benchmark — 산업 비전 열화·복원·이상 탐지 벤치마크
- **기간 / 소속:** 2026 | 서강대학교 전자공학과 졸업프로젝트 (팀 2)
- **코드 & 문서:** [정리 폴더](../projects/restoration-anomaly-benchmark/README.md) · [원본 Repo](https://github.com/kdmoon0405-prog/restoration-anomaly-benchmark)
- **기술 스택:** Python, PyTorch, SwinIR, PatchCore, OpenCV, MVTec AD, VisA PCB

### 문제 정의
산업 검사 현장의 저해상도·저조도·블러 환경에서 영상 복원(SR)을 적용하면 화질 지표는 좋아지지만, 실제 이상 탐지기의 결함 판정 근거가 유지되는지 혹은 왜곡되는지 정량 검증이 필요했습니다.

### 핵심 구현 및 성과
- `original → deterministic degradation → optional restoration → anomaly detector → metrics` 재현 가능 벤치마크 파이프라인 구축(146 Commits).
- MVTec AD, VisA PCB 공개 데이터셋뿐 아니라 스마트폰으로 직접 촬영한 **실제 그래픽카드 PCB 기판(대체 조명 조건 포함)**까지 평가 범위를 확장.
- 56 px 열화 입력에서 원본 Anomaly Map 기준 **AU-PRO 0.49 → SwinIR x4 복원 적용 시 AU-PRO 0.85**로 회복된 사례 등 복원 모델·열화 조건별 정량 비교 체계 확립.

---

## 3. 또박또박 — 읽기 보조 AI 추론 서버 개발 (해커톤 우수상)
- **기간 / 소속:** 2026.07 (1박 2일) | 하나금융×SKT FLY AI 해커톤 (2026 TECH4GOOD HACKATHON 6조)
- **역할:** AI 추론 서버(FastAPI) OCR 모듈 및 Gemini API 기반 유사 문장 생성·API 연동
- **코드 & 문서:** [정리 폴더](../projects/ddobak-ai/README.md) · [AI](https://github.com/Tech4Good-Team6-Jude/AI) · [BE](https://github.com/Tech4Good-Team6-Jude/BE) · [FE](https://github.com/Tech4Good-Team6-Jude/FE)
- **기술 스택:** Python, FastAPI, EasyOCR, Gemini API, edge-tts, faster-whisper, Docker

### 핵심 구현 및 성과
- **아키텍처 분리:** 무거운 AI 추론 연산을 Spring Boot 메인 백엔드와 분리하고 `PROVIDER=mock/real` 추상화 패턴을 적용해 BE·FE 팀과 대기 없이 병렬 개발.
- **OCR 및 LLM 후처리 최적화:** 한·영 혼합 교재 이미지에서 텍스트와 신뢰도를 추출하는 `/internal/v1/ocr` 모듈 및 막힌 문장의 구조·핵심어를 유지한 연습용 유사 문장 생성 기능 구현(출력 규칙 프롬프트 고정으로 줄 단위 파싱 단순화).
- **성과:** 1박 2일 내 OCR → 문장 생성 → 음성 합성/인식 → 읽기 채점 End-to-End 파이프라인 완성 및 **해커톤 우수상** 수상.

---

## 4. 단안 카메라 기반 근거리 물리 거리 측정 (반도체 엘리트 프로젝트)
- **기간 / 소속:** 2025.09 – 2025.12 | 서강대학교 차세대반도체 전공 `EEE4185 엘리트프로젝트` (3인 팀장)
- **상세 문서:** [projects/semiconductor-elite-depth/README.md](../projects/semiconductor-elite-depth/README.md)
- **기술 스택:** Python, ONNX, Depth Anything V2, OpenCV, SciPy (Nonlinear Least Squares), Google Colab

### 핵심 구현 및 성과
- **문제 해결:** Depth Anything V2의 상대 깊이 출력(`z_raw`)을 실제 물리 거리로 쓰면 큰 오차가 발생하는 원인을 카메라 내참수·환경 차이로 진단하고, 재학습 대신 **실험 기반 비선형 역함수 캘리브레이션(`d = a/(z_med + b) + c`)**을 설계.
- **데이터 및 전처리:** Galaxy S22 삼각대 고정 촬영(0.3–2.0m 구간 실측 데이터셋 구축), 7×10 체커보드 OpenCV 내참수 추정(RMS reprojection error 3.6 mm), 21×21 ROI 중앙값으로 노이즈 억제.
- **정량 성과:** 테스트셋(0.4–2.0m) 기준 보정 전 대비 **MAE 15.1cm → 8.0cm (47%↓)**, **RMSE 27.3cm → 10.4cm (62%↓)**, **Max Error 79.9cm → 20.1cm (75%↓)**. **학과 학술제 동상** 및 **KCS 2026 포스터 발표**.

---

## 기타 엔지니어링 프로젝트
- **Reaction Factory (`agentpj`):** LangGraph 9-노드 `StateGraph` + Human-in-the-loop(`interrupt()`) 기반 외국어 영상 하이라이트 추출·번역·TTS·쇼츠 자동 렌더링 웹 도구 ([Repo](https://github.com/SKT-FLY-AI-9-6/agentpj))
- **Guestbook & Team DevOps:** Node.js/Express + Docker + GitHub Actions 기반 Azure App Service CI/CD 배포 실습 ([guestbook](https://github.com/kdmoon0405-prog/guestbook) · [team-project-devops](https://github.com/alaiakim/team-project-devops))
