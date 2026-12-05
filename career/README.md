# 취업·인턴 지원용 포트폴리오 (Engineering & Applied AI Track)

실제 문제를 정의하고 **검증 가능한 AI·영상처리 파이프라인과 서비스 시스템**으로 구현한 경험을 엔지니어링 관점에서 정리했습니다.

- **메인 허브로 돌아가기:** [README.md](../README.md) · **웹 포트폴리오:** [kdmoon0405-prog.github.io/portfolio](https://kdmoon0405-prog.github.io/portfolio/)
- **대학원·연구실 지원용 보기:** [research/README.md](../research/README.md)

---

## 1. SoftReel — 광과민성(PSE) 보호 숏폼 영상 검출·보정 파이프라인
- **기간 / 소속:** 2026.07 – 2026.11 | SKT FLY AI Challenger 9기 열정 6팀(L-EOD, 5명)
- **역할:** 검출 엔진(`psecore`)·보정 파이프라인 개발, 검증 코퍼스·부작용 지표 설계, 기술 보고서 작성
- **코드 & 문서:** [정리 폴더](../projects/softreel/README.md) · [기술 보고서 PDF](../projects/softreel/SoftReel_Technical_Report.pdf) · [개인 SoftReel Repo](https://github.com/kdmoon0405-prog/SoftReel) · [팀 MVP](https://github.com/SKT-FLY-AI-9-6/gumchulgi)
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
- **산출물:** Zenodo 기술 보고서 등재 ([`DOI: 10.5281/zenodo.24150972`](https://doi.org/10.5281/zenodo.24150972)).

---

## 2. Restoration–Anomaly Benchmark — 산업 비전 영상 복원·Bank 정합·촬영 품질 제어
- **기간 / 소속:** 2026.09 – 2026.12 | 서강대학교 전자공학과 졸업프로젝트 (팀 2, 팀장)
- **코드 & 문서:** [정리 폴더](../projects/restoration-anomaly-benchmark/README.md) · [최종 A0 포스터 PDF](../projects/restoration-anomaly-benchmark/results/report/team-2-a0-poster-final.pdf) · [원본 Repo](https://github.com/kdmoon0405-prog/restoration-anomaly-benchmark)
- **기술 스택:** Python, PyTorch, SwinIR, PatchCore, FAISS, OpenCV, scikit-image, MVTec AD, VisA PCB

### 문제 정의
산업 외관검사에서 저해상도·노이즈·저조도·흐림 영상을 초해상도(SR)로 복원하면 PSNR·SSIM은 올라가지만, 실제 이상 탐지기의 미세결함 보존과 양산 고정 운영점(미검·오검)까지 개선되는지, 그리고 고가 장비 없이 촬영 품질을 제어할 수 있는지 정량 검증이 필요했습니다.

### 핵심 구현 및 정량 성과
- **화질 ≠ 탐지 이중 검증:** Hazelnut에서 SwinIR이 pooled AU-PRO를 `0.819 → 0.843`으로 높였지만 개별 결함 **30/70장(42.9%) 악화**, LR 노이즈(`σ15`) 조건에서는 Hazelnut·Screw 전 반복에서 Bicubic보다 악화되는 순위 역전을 규명.
- **Bank × Query 도메인 정합(28조건):** Screw(seed 11, 256 fit)에서 SwinIR 입력에 SwinIR Bank를 정합하자 **Image AUROC `0.671 → 0.916` (+0.245)**·pooled AU-PRO `0.853 → 0.938`으로 도약했고, 반대로 Bicubic Bank에 PSNR +2.44 dB 높은 SwinIR 입력 적용 시 `0.934 → 0.726`으로 하락함을 입증.
- **고해상도 PCB 경량화 & 운영점 포착:** VisA PCB 1,101장에 224×224 네이티브 타일링(48타일/보드)을 적용해 **324개 결함 성분 100% 보존**과 Bank 용량 **`103.503 GiB → 1.000 GiB` (99% 경량화)**를 달성하고, `q0.99` 고정 운영점에서 SwinIR 미검이 `29% → 46% (+17%p)` 증가함을 규명.
- **저비용 실물 시제품 & 블라인드 판독:** 스마트폰과 이중 조명(`L0/L1`)으로 ORB+RANSAC Homography 정렬·품질 게이트(`v0.3`)·조건부 대체 촬영(`C2`) 파이프라인을 구현해 평가 46장 정렬 성공률 `32.6% → 82.6%`(동일 조명 정렬 개발 변형), 열화 10쌍 블라인드 2인 '잘 보임' 합의 `0 → 5/10`을 확인.

---

## 3. 또박또박 — 읽기 보조 AI 추론 서버 개발 (해커톤 우수상)
- **기간 / 소속:** 2026.07 (1박 2일) | 하나금융×SKT FLY AI 해커톤 (2026 TECH4GOOD HACKATHON 6조)
- **역할:** AI 추론 서버(FastAPI) OCR 모듈(`/internal/v1/ocr`) 및 Gemini API 기반 유사 문장 생성(`/internal/v1/text/similar`)·API 연동
- **코드 & 문서:** [정리 폴더](../projects/ddobak-ai/README.md) · [AI](https://github.com/Tech4Good-Team6-Jude/AI) · [BE](https://github.com/Tech4Good-Team6-Jude/BE) · [FE](https://github.com/Tech4Good-Team6-Jude/FE)
- **기술 스택:** Python, FastAPI, EasyOCR, Gemini API, edge-tts, faster-whisper, Docker

### 핵심 구현 및 성과
- **아키텍처 분리:** 무거운 AI 추론 연산을 Spring Boot 메인 백엔드(`/api/v1`)와 분리하고 `PROVIDER=mock/real` 추상화 패턴을 적용해 BE·FE 팀과 대기 없이 병렬 개발.
- **OCR 및 LLM 후처리 최적화:** 한·영 혼합 교재 이미지에서 텍스트와 신뢰도를 추출하는 `/internal/v1/ocr` 모듈 및 막힌 문장의 구조·핵심어를 유지한 연습용 유사 문장 생성 기능 구현(출력 규칙 프롬프트 고정으로 줄 단위 파싱 단순화).
- **성과:** 1박 2일 내 OCR → 문장 생성 → 음성 합성/인식 → 읽기 채점 End-to-End 파이프라인 완성 및 **해커톤 우수상** 수상.

---

## 4. 단안 카메라 기반 근거리 물리 거리 측정 (반도체 엘리트 프로젝트)
- **기간 / 소속:** 2025.09 – 2025.12 | 서강대학교 차세대반도체 전공 `EEE4185 엘리트프로젝트` (3인 팀장)
- **상세 문서:** [projects/semiconductor-elite-depth/README.md](../projects/semiconductor-elite-depth/README.md)
- **기술 스택:** Python, ONNX, Depth Anything V2, OpenCV, SciPy (Nonlinear Least Squares), Google Colab

### 핵심 구현 및 성과
- **문제 해결:** Depth Anything V2의 상대 깊이 출력(`z_raw`)을 실제 물리 거리로 쓰면 큰 오차가 발생하는 원인을 카메라 내참수·환경 차이로 진단하고, 재학습 대신 **실험 기반 비선형 역함수 캘리브레이션**(`d = a/(z_med + b) + c`)을 설계.
- **데이터 및 전처리:** Galaxy S22 삼각대 고정 촬영(0.3–2.0m 구간 실측 데이터셋 구축), 7×10 체커보드 OpenCV 내참수 추정(RMS reprojection error 3.6 mm), 21×21 ROI 중앙값으로 노이즈 억제.
- **정량 성과:** 테스트셋(0.4–2.0m) 기준 보정 전 대비 **MAE 15.1cm → 8.0cm (47%↓)**, **RMSE 27.3cm → 10.4cm (62%↓)**, **Max Error 79.9cm → 20.1cm (75%↓)**. **학과 학술제 장려상** 및 **KCS 2026 포스터 발표**.

---

## 기타 엔지니어링 실습
- **Guestbook CI/CD:** Node.js/Express + Docker + GitHub Actions 기반 Azure App Service 배포 실습 ([guestbook](https://github.com/kdmoon0405-prog/guestbook))
