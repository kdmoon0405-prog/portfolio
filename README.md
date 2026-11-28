# 문경돈 (Kyungdon Moon) — Portfolio

서강대학교 전자공학과 학부생으로, **컴퓨터 비전·영상 신호처리·산업 이상 탐지·AI 시스템 구현**을 중심으로 연구와 엔지니어링 프로젝트를 진행하고 있습니다.  
화질·성능 지표 개선에만 머무르지 않고, **실측 데이터와 검증 체계(Verification Harness)로 모델의 한계를 규명하고 해결하는 과정**에 집중합니다.

- **Email:** kdmoon0405@gmail.com
- **GitHub:** https://github.com/kdmoon0405-prog
- **관심 분야:** Computer Vision, Image Restoration & Anomaly Detection, Video Signal Processing, AI/ML Systems, Semiconductor Inspection & Metrology

---

## 포트폴리오 트랙 바로가기

지원 목적에 따라 두 가지 버전으로 분리해 정리했습니다.

| 트랙 | 대상 | 핵심 포인트 | 문서 링크 |
| :--- | :--- | :--- | :--- |
| **취업·인턴 지원용** | AI / 비전 / SW / 반도체 평가·분석 직무 | 문제 해결, 시스템 아키텍처, GPU 최적화, 검증 체계, 협업 성과 | [career/README.md](./career/README.md) |
| **대학원·연구실 지원용** | 컴퓨터 비전·영상처리·AI 연구실 | 연구 질문 및 가설 검증, 실험 설계, 정량 분석, 학술 발표·기술 보고서 | [research/README.md](./research/README.md) |

> **웹 포트폴리오(GitHub Pages) 활성화:** 리포지토리 `Settings > Pages`에서 Branch를 `main` / `/ (root)`로 저장하면 포함된 `index.html`이 웹 포트폴리오(취업·인턴용 / 대학원·연구실용 탭 전환 및 PDF 인쇄 지원)로 배포됩니다.

---

## 대표 프로젝트 4선 (`projects/`)

기존 원본 리포지토리는 그대로 보존하고, 이 저장소의 `projects/` 아래에 핵심 코드·문서·시각화 결과물만 선별해 정리했습니다.

| 프로젝트 | 구분 / 기간 | 핵심 주제 | 주요 성과 | 정리 폴더 / 원본 링크 |
| :--- | :--- | :--- | :--- | :--- |
| **1. Restoration–Anomaly Benchmark** | 졸업프로젝트 (팀 2) · 2026 | 열화 환경에서 영상 복원이 산업 이상 탐지에 미치는 영향 벤치마크 | MVTec AD · VisA PCB · 실제 GPU PCB 검증, SwinIR x4 AU-PRO 0.49 → 0.85 사례 분석 | [정리 폴더](./projects/restoration-anomaly-benchmark/README.md) · [원본 Repo](https://github.com/kdmoon0405-prog/restoration-anomaly-benchmark) |
| **2. SoftReel** | SKT FLY AI 9기 (열정 6팀) · 2026.07–11 | 숏폼 영상 광과민성(PSE) 위험 검출 및 국소 완화 파이프라인 | 코퍼스 16편·실사 21편 오탐/미검출 0, GPU 8.7ms/frame(10.9배 가속), Zenodo DOI 등재 | [정리 폴더](./projects/softreel/README.md) · [원본 Repo](https://github.com/kdmoon0405-prog/SoftReel) |
| **3. 또박또박 (Tech4Good 6조)** | 하나금융×SKT FLY AI 해커톤 · 2026.07 | 읽기 어려움 아동용 OCR·유사 문장 생성·음성 채점 AI 서버 | **해커톤 우수상**, FastAPI 추론 서버 분리 및 `mock/real` 추상화 병렬 개발 | [정리 폴더](./projects/ddobak-ai/README.md) · [원본 Repo](https://github.com/Tech4Good-Team6-Jude/AI) |
| **4. 단안 카메라 근거리 거리 측정** | 반도체 엘리트 프로젝트 (팀장) · 2025.09–12 | Depth Anything V2 출력의 비선형 역함수 물리 거리 캘리브레이션 | **학과 학술제 동상 · KCS 2026 포스터 발표**, MAE 15.1cm → 8.0cm(47%↓) | [정리 폴더](./projects/semiconductor-elite-depth/README.md) |

---

## 주요 수상 및 학술 활동

- **2026** — KCS 2026 (한국반도체학술대회) 포스터 발표 (*Enhancing Monocular Distance Accuracy by Relative Depth Scaling and Intrinsic Parameter Estimation*)
- **2026** — Zenodo 기술 보고서 등재 (`DOI: 10.5281/zenodo.24150972`, SoftReel)
- **2026.07** — 하나금융×SKT FLY AI 해커톤 (2026 TECH4GOOD HACKATHON) **우수상**
- **2025.12** — 서강대학교 전자공학과 학술제 **동상** (반도체 엘리트 프로젝트)
- **2025.06 – 2026.02** — 서강대학교 Vision & Display Systems Lab (VDSLab) 학부연구생

## 기술 스택

- **AI / Vision / Signal Processing:** Python, PyTorch, OpenCV, ONNX, FFmpeg, CUDA, SwinIR, Depth Anything V2, PatchCore, EasyOCR, Whisper, Gemini API
- **Backend / App / Infra:** FastAPI, Docker, GitHub Actions, Azure VM / App Service, Flutter (Dart), Node.js
- **Hardware / Semiconductor:** Sentaurus TCAD, MATLAB, Cadence Virtuoso, NVIDIA Jetson
