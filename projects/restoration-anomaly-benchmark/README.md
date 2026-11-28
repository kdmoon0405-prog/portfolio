# Restoration–Anomaly Benchmark (졸업프로젝트)

> 서강대학교 전자공학과 졸업프로젝트 (팀 2, 2026)  
> **원본 리포지토리:** https://github.com/kdmoon0405-prog/restoration-anomaly-benchmark  
> **선행 연구:** VDSLab 학부연구생 SRCNN·EDSR 재현 및 PatchCore 결함 검출 영향 분석 (2025.06 – 2026.02)

---

## 1. 프로젝트 개요
산업 비전 영상이 저해상도·저조도·블러 등으로 열화되었을 때, 영상 복원(Super-Resolution / Restoration)이 **결함 부위와 이상 탐지기의 판정 근거를 실제로 개선하는지, 아니면 화질 지표만 높이고 패치 통계를 훼손하는지**를 통제 실험으로 검증하는 벤치마크입니다.

## 2. 파이프라인 및 실험 범위
- **벤치마크 흐름:** `original → deterministic degradation → optional restoration → anomaly detector → metrics`
- **데이터셋:** MVTec AD, VisA PCB 공개 벤치마크 + 스마트폰으로 직접 촬영한 **실제 그래픽카드 PCB 기판(대체 조명 조건 포함)**
- **대표 결과:** 56 px 열화 입력에서 원본 Anomaly Map 기준 **AU-PRO 0.49 → SwinIR x4 복원 적용 시 AU-PRO 0.85** 향상 사례를 포함해 모델·열화 조건별 비교 결과 분석.

## 3. 이 폴더에 선별된 핵심 구조
원본 리포지토리의 내부 인계 폴더(`handoff/`), 초기 샘플(`cpu-example/`), 임시 기록 문서를 제외하고 아래 핵심 파일만 정리했습니다.
- `src/sr_anomaly/` — 핵심 열화·복원·이상 탐지 평가 코드
- `scripts/`, `configs/`, `tests/` — 실험 실행 스크립트·설정·테스트
- `results/figures/`, `results/report/`, `results/RESEARCH_HISTORY.md` — 정량 결과 그래프 및 리포트
- `demo_results/`, `tools/poster_20261116/` — 결과 뷰어 및 포스터 자료
