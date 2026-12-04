# SoftReel — 광과민성(PSE) 보호 숏폼 영상 검출·보정 파이프라인

> SKT FLY AI Challenger 9기 열정 6팀 (Team L-EOD, 2026.07 – 2026.11)  
> **개인 정리 리포지토리:** [kdmoon0405-prog/SoftReel](https://github.com/kdmoon0405-prog/SoftReel)  
> **팀 원본 리포지토리:** [SKT-FLY-AI-9-6/gumchulgi](https://github.com/SKT-FLY-AI-9-6/gumchulgi)  
> **기술 보고서:** [SoftReel_Technical_Report.pdf](./SoftReel_Technical_Report.pdf) · [원문 Markdown](./SoftReel_Technical_Report.md) · [Zenodo DOI: 10.5281/zenodo.24150972](https://doi.org/10.5281/zenodo.24150972)

---

## 1. 프로젝트 개요 및 본인 역할

숏폼 영상 업로드 시 국제 방송 표준(**ITU-R BT.1702-3**) 기준으로 광과민성 발작·편두통 유발 빛 자극(휘도 플래시, 적색광, 공간 패턴, 빠른 화면전환)을 검출하고, **위험 구간·영역만 국소 완화해 색감과 콘텐츠 몰입을 보존**하는 검출·보정 파이프라인입니다.

- **담당 역할:** ITU-R BT.1702-3 기반 검출 엔진(`psecore` / `pse_bt1702.py`) 및 국소 보정 파이프라인(`pselive3.py` / GPU 이식판 `psegpu_full.py`) 개발, 외부 교차 검증 코퍼스 및 부작용 지표 설계, 기술 보고서 작성 및 Zenodo 등재

---

## 2. 핵심 구현 · 트러블슈팅 · 정량 성과

| 영역 | 핵심 구현 및 트러블슈팅 | 검증된 정량 성과 |
| :--- | :--- | :--- |
| **표준 기반 검출 엔진** | 분석 프레임을 선형광으로 변환해 휘도·적색 점멸, 공간 패턴, 빠른 컷을 6축 기준으로 판정. 표준 원문 대조로 기존 검증 코퍼스의 정답 라벨 오류(초당 6전환 = 2.875회/s 합법 클립) 1건 교정 | 검증 코퍼스 16편(합성 12·실사 4) 및 빠른 컷 실사 21편 **오탐·미검출 0**<br>**EA IRIS** 교차 검증(합성 20/24 · 실제 17/19 일치)<br>**Trace RERC ITU** 126/138 (특이도 **98.3%**) |
| **필터 링잉 원인 규명·해결** | 기존 Butterworth `filtfilt` 적용 시 안전한 계단 클립이 링잉으로 위반(0 → 3.1초)으로 악화되는 문제를 실측 규명 → **대칭 FIR 필터**(미래 4프레임, 0.17초) 및 로그 영역 조명/디테일 분리로 해결 | 실사 209편 중 **187편(89.5%) 적합 전환**, 휘도·색 채널 위반 초 **100% 제거**<br>안전 영상 145편 **오개입 0%** (무개입 168/209편, 80.4%)<br>색감 보존율 **99.6%** (`Δu'v' 0.0034`) |
| **GPU 가속 & 워커 구조** | CUDA GPU 보정 경로(`psegpu_full.py`) 구현 및 업로드 워커(`server/worker/pipeline.py`: 정규화 → 입력 판정 → 강한/기본 설정 보정 → 재판정 비교 선택) 연동 | 720p GPU **8.7 ms/frame** (CPU 94.8 ms 대비 **10.9배 가속**)<br>1080p GPU **15.5 ms/frame**<br>Zenodo 기술 보고서 공식 등재 (`DOI: 10.5281/zenodo.24150972`) |

---

## 3. 이 폴더에 선별된 핵심 구조

구버전(`legacy_detectors/`), 실험 덤프(`uv_out/`, `outputs/`, `results/logs/`), 작업 메모, 대용량 가중치를 제외하고 핵심 소스·검증 자료·기술 보고서만 정리했습니다.

- `SoftReel_Technical_Report.pdf` / `.md` — Zenodo 등재 기술 보고서
- `psepipe_v3_seam/` — 핵심 PSE 검출·보정 엔진(`psecore.py`, `pse_bt1702.py`, `pselive3.py`, `psegpu_full.py`, `pse_soften.py`, `validation/`)
- `server/`, `app/`, `src/`, `tests/` — 업로드 워커·FastAPI 백엔드·Flutter 앱·단위 테스트
- `docs/아키텍처-개요.md`, `docs/AI-이식-PoC-실측.md`, `results/reels_3way_report.html` — 설계 및 실측 비교 보고서
