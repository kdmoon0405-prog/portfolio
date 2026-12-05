# 문경돈 (Kyungdon Moon) — Portfolio

서강대학교 전자공학과 학부생으로, **컴퓨터 비전·영상 신호처리·산업 이상 탐지·AI 시스템 구현**을 중심으로 연구와 엔지니어링 프로젝트를 진행하고 있습니다.  
화질·성능 지표 개선에만 머무르지 않고, **실측 데이터와 검증 체계(Verification Harness)로 모델의 한계를 규명하고 해결하는 과정**에 집중합니다.

[![Web Portfolio](https://img.shields.io/badge/Web_Portfolio-GitHub_Pages-1d4ed8)](https://kdmoon0405-prog.github.io/portfolio/)
[![Career Track](https://img.shields.io/badge/Track-취업·인턴용-0f766e)](./career/README.md)
[![Research Track](https://img.shields.io/badge/Track-대학원·연구실용-6d28d9)](./research/README.md)
[![Zenodo DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.24150972-2563eb)](https://doi.org/10.5281/zenodo.24150972)

- **Web Portfolio (Live):** https://kdmoon0405-prog.github.io/portfolio/ *(취업·인턴 / 대학원·연구실 탭 전환 및 PDF 인쇄 지원)*
- **Email:** kdmoon0405@gmail.com
- **GitHub:** https://github.com/kdmoon0405-prog
- **관심 분야:** Computer Vision, Image Restoration & Anomaly Detection, Video Signal Processing, AI/ML Systems, Semiconductor Inspection & Metrology

---

## 포트폴리오 트랙 바로가기

| 트랙 | 대상 | 핵심 포인트 | 문서 링크 |
| :--- | :--- | :--- | :--- |
| **취업·인턴 지원용** | AI / 비전 / SW / 반도체 평가·분석 직무 | 문제 정의, 시스템 아키텍처, GPU 최적화, 검증 체계, 협업 성과 | [career/README.md](./career/README.md) |
| **대학원·연구실 지원용** | 컴퓨터 비전·영상처리·AI 연구실 | 연구 질문 및 가설 검증, 실험 설계, 정량 분석, 학술 발표·기술 보고서 | [research/README.md](./research/README.md) |

---

## 대표 프로젝트 4선 (`projects/`)

각 원본 리포지토리는 그대로 보존하고, 이 저장소의 `projects/` 아래에 핵심 코드·문서·최종 보고서/포스터·시각화 결과물을 한곳에 모아 정리했습니다.

| 프로젝트 | 구분 / 기간 | 핵심 주제 | 주요 정량 성과 | 정리 폴더 / 원본 링크 |
| :--- | :--- | :--- | :--- | :--- |
| **1. Restoration–Anomaly Benchmark** | 졸업프로젝트 (팀 2, 팀장) · 2026 | ×4 영상 복원·정상 특징 Bank 도메인 정합·스마트폰 촬영 품질 제어가 산업 이상 탐지에 미치는 영향 검증 | Hazelnut 개별 악화 42.9%(30/70)·노이즈 σ15 역전 규명, **Screw Bank 정합 AUROC 0.671→0.916 (+0.245)**, **VisA PCB 324성분 100% 보존·Bank 103.5→1 GiB(99%↓)**·q0.99 미검 29%→46%, **실물 50장 정렬 32.6%→82.6%**·블라인드 가시성 0→5/10 | [정리 폴더](./projects/restoration-anomaly-benchmark/README.md) · [최종 포스터 PDF](./projects/restoration-anomaly-benchmark/results/report/team-2-a0-poster-final.pdf) · [원본 Repo](https://github.com/kdmoon0405-prog/restoration-anomaly-benchmark) |
| **2. SoftReel** | SKT FLY AI 9기 (열정 6팀) · 2026.07–11 | ITU-R BT.1702-3 기반 숏폼 광과민성(PSE) 검출 및 비파괴 국소 보정 파이프라인 | 코퍼스 16편·실사 21편 오탐/미검출 0, 실사 209편 중 187편(89.5%) 적합 전환, 색감 보존 99.6%, **GPU 8.7 ms/frame (10.9배 가속)**, **Zenodo DOI 등재** | [정리 폴더](./projects/softreel/README.md) · [기술 보고서 PDF](./projects/softreel/SoftReel_Technical_Report.pdf) · [개인 Repo](https://github.com/kdmoon0405-prog/SoftReel) · [팀 MVP](https://github.com/SKT-FLY-AI-9-6/gumchulgi) |
| **3. 또박또박 (Tech4Good 6조)** | 하나금융×SKT FLY AI 해커톤 · 2026.07 | 읽기 어려움 아동용 OCR·유사 문장 생성·음성 채점 멀티모달 AI 추론 서버 | **해커톤 우수상**, FastAPI 추론 서버 분리 및 `PROVIDER=mock/real` 추상화 병렬 개발, EasyOCR·Gemini API 연동 | [정리 폴더](./projects/ddobak-ai/README.md) · [AI](https://github.com/Tech4Good-Team6-Jude/AI) · [BE](https://github.com/Tech4Good-Team6-Jude/BE) · [FE](https://github.com/Tech4Good-Team6-Jude/FE) |
| **4. 단안 카메라 근거리 거리 측정** | 반도체 엘리트 프로젝트 (팀장) · 2025.09–12 | Depth Anything V2 출력의 비선형 역함수 물리 거리 캘리브레이션 | **학과 학술제 장려상 · KCS 2026 포스터 발표**, 테스트셋(0.4–2.0m) **MAE 15.1→8.0 cm (47%↓)**, RMSE 27.3→10.4 cm (62%↓) | [정리 폴더](./projects/semiconductor-elite-depth/README.md) |

---

## 주요 수상 및 학술 활동

- **2026** — KCS 2026 (한국반도체학술대회) 포스터 발표 (*Enhancing Monocular Distance Accuracy by Relative Depth Scaling and Intrinsic Parameter Estimation*)
- **2026** — Zenodo 기술 보고서 등재 ([`DOI: 10.5281/zenodo.24150972`](https://doi.org/10.5281/zenodo.24150972), SoftReel)
- **2026.07** — 하나금융×SKT FLY AI 해커톤 (2026 TECH4GOOD HACKATHON) **우수상** (또박또박)
- **2025.12** — 서강대학교 전자공학과 학술제 **장려상** (반도체 엘리트 프로젝트)
- **2025.06 – 2026.02** — 서강대학교 Vision & Display Systems Lab (VDSLab) 학부연구생

## 기술 스택

- **AI / Vision / Signal Processing:** Python, PyTorch, OpenCV, ONNX, FFmpeg, CUDA, FAISS, SwinIR, Depth Anything V2, PatchCore, EasyOCR, Whisper, Gemini API
- **Backend / App / Infra:** FastAPI, Docker, GitHub Actions, Azure VM / App Service, Flutter (Dart), Node.js
- **Hardware / Semiconductor:** Sentaurus TCAD, MATLAB, Cadence Virtuoso, NVIDIA Jetson
