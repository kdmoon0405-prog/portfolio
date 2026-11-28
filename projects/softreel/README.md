# SoftReel — 광과민성(PSE) 보호 숏폼 영상 검출·보정 파이프라인

> SKT FLY AI Challenger 9기 열정 6팀(L-EOD, 2026.07 – 2026.11)  
> **원본 리포지토리:** [kdmoon0405-prog/SoftReel](https://github.com/kdmoon0405-prog/SoftReel) · [팀 MVP (gumchulgi)](https://github.com/SKT-FLY-AI-9-6/gumchulgi)  
> **기술 보고서:** Zenodo DOI `10.5281/zenodo.24150972`

---

## 1. 프로젝트 개요 및 본인 역할
숏폼 영상 업로드 시 ITU-R BT.1702-3 국제 방송 표준 기준으로 광과민성 발작·편두통 유발 빛 자극(플래시, 적색광, 공간 패턴, 빠른 컷)을 검출하고, 위험 구간·영역만 국소 완화해 콘텐츠 몰입과 색감을 보존하는 파이프라인입니다.
- **담당 역할:** 검출 엔진(`psecore`)·보정 파이프라인 개발, 검증 코퍼스 및 부작용 지표 설계

## 2. 핵심 구현 및 정량 성과
- **검출 정확도:** 검증 코퍼스 16편(합성 12·실사 4) 및 빠른 컷 별도 실사 21편 오탐·미검출 0 (표준 원문 대조로 기존 라벨 오류 1건 정정). EA IRIS(합성 20/24·실제 17/19) 및 Trace RERC ITU(126/138, 특이도 98.3%) 교차 검증.
- **필터 개선:** Butterworth `filtfilt` 링잉으로 안전 클립이 위반(0 → 3.1초)되는 문제를 규명해 대칭 FIR 필터(미래 4프레임, 0.17초) 및 로그 영역 조명/디테일 분리로 해결.
- **보정·성능:** 실사 209편 중 187편(89.5%) 적합 전환, 휘도·색 위반 초 100% 제거, 안전 영상 145편 오개입 0%, 색감 보존율 99.6%(Δu'v' 0.0034), 720p GPU **8.7 ms/frame** (CPU 94.8 ms 대비 10.9배 가속).

## 3. 이 폴더에 선별된 핵심 구조
구버전(`legacy_detectors/`), 실험 덤프(`uv_out/`, `results/logs/`), 작업 메모(`docs/superpowers/`), 대용량 가중치·원본 영상을 제외하고 핵심 코드와 리포트만 정리했습니다.
- `psepipe_v3_seam/` — 핵심 PSE 검출·보정 엔진(`psecore.py`, `pse_bt1702.py`, `pse_soften.py`, `validation/` 등)
- `src/`, `server/`, `app/`, `tests/` — 서비스 파이프라인·워커·앱 코드
- `docs/아키텍처-개요.md`, `docs/AI-이식-PoC-실측.md`, `results/reels_3way_report.html` — 설계·실측 보고서
