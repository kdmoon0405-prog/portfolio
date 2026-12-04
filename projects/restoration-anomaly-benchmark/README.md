# Restoration–Anomaly Benchmark (졸업프로젝트)

> **Toward Defect-Preserving Image Restoration for Industrial Inspection**  
> 서강대학교 전자공학과 디자인프로젝트(종합설계) 팀 2 (팀장 문경돈 · 심주형 · 손지혁 | 지도교수 강석주 교수님, 2026)  
> **원본 리포지토리:** https://github.com/kdmoon0405-prog/restoration-anomaly-benchmark  
> **최종 산출물:** [A0 포스터 최종 제출본 PDF](./results/report/team-2-a0-poster-final.pdf) · [상세 결과보고서 PDF](./results/report/team-2-report.pdf) · [연구 진행 이력](./results/RESEARCH_HISTORY.md)  
> **선행 연구:** VDSLab 학부연구생 SRCNN·EDSR 재현 및 PatchCore 결함 검출 영향 분석 (2025.06 – 2026.02)

---

## 1. 연구 질문과 문제 정의

산업 외관검사에서 저해상도·노이즈·저조도·초점 흐림으로 열화된 영상을 초해상도(SR)로 복원하면 PSNR·SSIM 같은 화질 지표는 올라갑니다. 본 프로젝트는 **“복원 화질이 좋아지면 이상 탐지와 양산 운영점 판정도 정말 좋아지는가?”**를 공개 벤치마크(**MVTec AD Hazelnut·Screw**, **VisA PCB**)와 **스마트폰·이중 조명 실물 기판 시제품(개발 24장 + 평가 50장, 블라인드 2인 판독)**까지 일관된 재현 체계로 정량 검증했습니다.

---

## 2. 4대 핵심 정량 성과

| 영역 | 규명·해결 내용 | 핵심 정량 결과 (원본 CSV 기준) |
| :--- | :--- | :--- |
| **① 화질 ≠ 탐지 이중 검증** | 평균(`pooled`) 개선 속 개별 결함 악화 및 LR 노이즈(`σ15`) 역전 규명 | Hazelnut pooled AU-PRO `0.819 → 0.843`이나 개별 결함 **30/70장(42.9%) 악화**(`suppression` 14 · `geometry candidate` 16)<br>LR 노이즈 `σ15`에서 SwinIR − Bicubic 전 반복 악화(`-0.046 ~ -0.079` Hazelnut, `-0.037 ~ -0.046` Screw) |
| **② Bank × Query 도메인 정합** | 정상 특징 Bank(원본·SwinIR·Bicubic) × 검사 입력(Bicubic·SwinIR) **28조건** 교차 검증 | Screw(seed 11, 256 fit): SwinIR 입력에 SwinIR Bank 정합 시 **Image AUROC `0.671 → 0.916` (+0.245)**, pooled AU-PRO `0.853 → 0.938` (paired `+0.076`, 95% CI `[0.057, 0.097]`)<br>Bicubic Bank에 PSNR **+2.44 dB** 높은 SwinIR 입력 적용 시 **Image AUROC `0.934 → 0.726` (-0.208)** |
| **③ 고해상도 PCB 경량화·운영점** | VisA PCB 1,101장 224 네이티브 타일링 및 `q0.99` 고정 운영점 미검 전환 분석 | **324개 8-연결 결함 성분 100% 보존**, Bank 용량 **`103.503 GiB → 1.000 GiB` (99% 경량화)**<br>테스트 200장(정상 100·결함 100): SwinIR은 pooled AU-PRO `0.939 → 0.944`, 오검 `3% → 1%`이나 **미검률 `29% → 46%` (+17%p)** (TP→FN 25건, FN→TP 8건; Image AUROC Clean `0.971` / Bicubic `0.968` / SwinIR `0.954`) |
| **④ 저비용 실물 품질 제어 시제품** | 스마트폰 1대 + 책상 조명(`L0/L1`) 품질 게이트(`v0.3`) · 조건부 대체 촬영(`C2`) · 블라인드 2인 판독 | 별도 평가 세션 50장(평가 46장, 23사이클): 고정 `v0.3` 정렬 `15/46 (32.6%)` → 동일 조명 참조 정렬(개발 변형) **`38/46 (82.6%)`**, REVIEW `11 → 1건`<br>의도적 열화 10쌍: 대체 조명 후 2인 모두 '잘 보임' 합의 **`0/10 → 5/10 (50%)`**, 양측 흐림(`31→32`) 사람–자동 `REVIEW` 100% 일치 |

---

## 3. 한계 및 정직한 해석 기준

- 실물 평가는 단일 그래픽카드 기판 1개의 별도 세션 결과이며, 동일 조명 참조 정렬은 평가 세션을 확인한 뒤 선택한 **개발 변형**이므로 다수 기판·독립 세션 일반화 검증이 필요합니다.
- 작은 모사 이물 9건은 개발 변형에서 모두 `NG`였으나, 최대 이상 영역이 실제 이물 위치와 일치한 경우는 `3/9`건입니다.
- 블라인드 2인 판독 완전 일치율은 평가 46장 중 `24/46 (52.2%)`(직접 대립 9장은 선명한 L0 사진에 집중)이며, 동일 실물 저조도 사진의 원본–복원본 블라인드 쌍대 판독과 실제 촬영 시간·GPU ANN 실시간 FPS 계측은 후속 과제입니다.

---

## 4. 이 폴더에 선별된 핵심 구조

원본 리포지토리의 팀 내부 인계(`handoff/`) 및 초기 샘플을 제외하고 아래 핵심 코드·결과물만 정리했습니다.

- `src/sr_anomaly/` — 핵심 열화·복원·PatchCore 평가·PCB 타일링·스마트폰 정렬/품질 게이트(`phone_capture.py`, `phone_station.py`) 코드
- `scripts/`, `configs/`, `tests/` — 실험 실행 스크립트·설정·단위 검증 테스트
- `results/report/` — [최종 제출 A0 포스터 PDF](./results/report/team-2-a0-poster-final.pdf), [상세 결과보고서 PDF](./results/report/team-2-report.pdf)
- `results/figures/`, `results/RESEARCH_HISTORY.md` — 정량 그래프, 이상 지도 및 연구 진행 이력
- `demo_results/`, `tools/poster_20261116/` — 결과 뷰어 및 포스터 생성 스크립트
