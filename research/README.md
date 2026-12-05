# 대학원·연구실 지원용 포트폴리오 (Research & Academic Track)

“**지표가 좋아 보이는 것과 실제 후단 판정·물리적 진실에 부합하는 것은 다르다**”는 문제의식을 바탕으로, 가설 설정 → 재현 실험 → 원인 규명 → 정량 검증으로 이어진 연구 프로젝트를 정리했습니다.

- **메인 허브로 돌아가기:** [README.md](../README.md) · **웹 포트폴리오:** [kdmoon0405-prog.github.io/portfolio](https://kdmoon0405-prog.github.io/portfolio/#research)
- **취업·인턴 지원용 보기:** [career/README.md](../career/README.md)

---

## 연구 관심 분야 및 배경
- **소속:** 서강대학교 전자공학과
- **연구 경력:** Vision & Display Systems Lab (VDSLab, 강석주 교수 연구실) 학부연구생 (2025.06 – 2026.02)
- **관심 주제:** Image Restoration & Super-Resolution for Downstream Inspection, Visual Anomaly Detection, Monocular Depth Calibration & 3D Geometry, Perceptual Video Signal Processing

---

## 1. 열화 환경에서 영상 복원이 산업 이상 탐지에 미치는 영향 연구
- **연속성:** VDSLab 학부연구생(2025.06 – 2026.02) → 졸업프로젝트(2026.09 – 2026.12, 팀 2 팀장)
- **코드 & 문서:** [정리 폴더](../projects/restoration-anomaly-benchmark/README.md) · [최종 A0 포스터 PDF](../projects/restoration-anomaly-benchmark/results/report/team-2-a0-poster-final.pdf) · [원본 Repo](https://github.com/kdmoon0405-prog/restoration-anomaly-benchmark)

### 연구 질문 (Research Question)
> 저해상도·노이즈·저조도 환경에서 초해상도(SR) 복원 모델을 적용하면 화질 지표는 상승하지만, 이상 탐지기(PatchCore)가 의존하는 패치 통계·결함 국소화 근거 및 양산 고정 운영점(q0.99) 판정은 실제로 개선되는가?

### 선행 재현 실험 (VDSLab 학부연구생)
- SRCNN, EDSR 논문을 PyTorch로 직접 구현해 저해상도 결함 검출 보조 실험을 재현.
- **반직관적 발견:** 얕은 구조의 SRCNN은 학습 데이터의 평균 텍스처를 덧입혀 패치 단위 통계를 훼손하고 AUROC를 하락시켰으며, 깊은 residual 구조의 EDSR에서만 결함 위치 추정이 소폭 개선됨을 확인.

### 졸업프로젝트 확장 및 주요 정량 발견
- **이중 검증(Pooled vs Per-Image) 및 노이즈 역전:** Hazelnut에서 SwinIR은 pooled AU-PRO를 `0.819 → 0.843`으로 높였으나 결함 **30/70장(42.9%)**은 영상별 성능이 하락(`suppression` 14 · `geometry candidate` 16)했고, LR 노이즈(`σ15`)에서는 Hazelnut·Screw 전 반복에서 Bicubic보다 낮았다. RRDB-PSNR vs RRDB-ESRGAN 비교는 5,000회 paired bootstrap 95% CI가 `[-0.0009, +0.0140]`으로 0을 포함해 우열을 유보했다.
- **Bank × Query 도메인 정합성(28조건):** Screw(seed 11, 256 fit)에서 SwinIR 입력에 SwinIR Bank를 맞추면 **Image AUROC `0.671 → 0.916` (+0.245)**, pooled AU-PRO `0.853 → 0.938` (paired `+0.076`, 95% CI `[0.057, 0.097]`)으로 도약한 반면, Bicubic Bank에 PSNR +2.44 dB 높은 SwinIR 입력 적용 시 `0.934 → 0.726`으로 하락해 도메인 일치가 복원 화질보다 탐지 분리도를 좌우함을 규명했다.
- **고해상도 VisA PCB 타일링 및 운영점 검증:** 224×224 네이티브 타일링으로 **324개 8-연결 결함 성분을 100% 보존**하고 Bank 용량을 **`103.503 → 1.000 GiB` (99% 경량화)**했으며, `q0.99` 고정 운영점에서 SwinIR의 미검이 `29% → 46% (+17%p)` 증가함을 포착했다.
- **실물 기판 시제품 및 블라인드 2인 판독:** 스마트폰·이중 조명(`L0/L1`) 별도 평가 세션 50장(평가 46장, 23사이클)에서 동일 조명 참조 정렬(개발 변형)로 정렬 성공률 `32.6% → 82.6%`, 의도적 열화 10쌍의 2인 합의 가시성 `0/10 → 5/10`을 확인했으며, 단일 기판·개발 변형·작은 이물 최대 영역 위치 일치(3/9)의 한계를 명확히 분리해 기록했다.

---

## 2. 단안 깊이 추정 모델의 상대 깊이 스케일링 및 카메라 내참수 기반 근거리 거리 측정
- **기간 / 지도:** 2025.09 – 2025.12 | 서강대학교 차세대반도체 전공 `EEE4185 엘리트프로젝트` (지도교수: 강석주, 3인 팀장)
- **학술 성과:** **KCS 2026 (한국반도체학술대회) 포스터 발표**, 서강대학교 전자공학과 학술제 **장려상**
- **상세 연구 정리:** [projects/semiconductor-elite-depth/README.md](../projects/semiconductor-elite-depth/README.md)

### 연구 문제 및 방법론
- 공개 단안 깊이 추정 모델(Depth Anything V2, ONNX)은 상대적 원근 순서는 정확히 예측하나, 학습 데이터와 실제 스마트폰 카메라 간의 내참수·조명·거리 범위 차이로 인해 0.4–2.0m 근거리에서 큰 절대 오차가 발생.
- **방법론:**
  1. 7×10 체커보드 기반 OpenCV 카메라 내참수 추정 (RMS reprojection error 3.6 mm).
  2. Galaxy S22 삼각대 고정 실측 데이터셋 구축(0.3–2.0m 구간, 줄자 정답 거리 기록) 및 21×21 ROI 중앙값(`z_med`) 추출.
  3. 핀홀 카메라 투영의 `1/Z` 역비례 특성을 반영한 비선형 역함수 회귀 모델 `d = a / (z_med + b) + c`를 비선형 최소제곱법으로 추정해 선형 모델(`d = a·z + b`)과 비교.

### 정량 결과
- **모델 비교 (보고서):** 선형 모델 MAE 14.359 cm → 비선형 역함수 모델 **5.031 cm** (오차율 약 65% 감소).
- **테스트셋 평가 (0.4–2.0m, 포스터):** 보정 전 대비 **MAE 15.1 cm → 8.0 cm (47%↓)**, **RMSE 27.3 cm → 10.4 cm (62%↓)**, **Max Error 79.9 cm → 20.1 cm (75%↓)**.
- **한계 분석:** 0.3m 초근접 구간의 그림자·초점 이탈 현상을 규명하고, 향후 거리 구간별(piecewise) 모델링 및 기하학적 크기 정보 융합 방향 도출.

---

## 3. SoftReel — 국제 방송 표준(ITU-R BT.1702-3) 기반 광과민성 자극 검출 및 비파괴 국소 보정
- **기간 / 산출물:** 2026.07 – 2026.11 | SKT FLY AI 9기 | **Zenodo 기술 보고서 ([`DOI: 10.5281/zenodo.24150972`](https://doi.org/10.5281/zenodo.24150972))**
- **코드 & 문서:** [정리 폴더](../projects/softreel/README.md) · [기술 보고서 PDF](../projects/softreel/SoftReel_Technical_Report.pdf) · [개인 Repo](https://github.com/kdmoon0405-prog/SoftReel)

### 연구적 기여
- **판정기와 보정기의 독립 검증:** 보정 필터가 자기 결과를 평가하는 순환 오류를 막기 위해 검출 엔진을 분리하고, EA IRIS(합성 20/24, 실제 17/19 일치) 및 Trace RERC ITU 정답 코퍼스(126/138, 특이도 98.3%)로 외부 교차 검증 수행.
- **신호처리 부작용 규명:** Butterworth `filtfilt`의 링잉으로 안전 클립이 위반(0 → 3.1초)으로 변질되는 현상을 규명하고 대칭 FIR 필터 및 로그 영역 조명/디테일 분리로 해결. 정지 화소 펌핑·경계 헤일로 등 2종 부작용 지표 정의.
- **지표 게이밍 방지:** 표준 원문 대조를 통해 기존 코퍼스의 정답 라벨 오류(초당 6전환 = 2.875회/s)를 교정하고, 수치 판정·주파수 에너지·육안 확인의 3중 검증 체계 구축.

---

## 4. 또박또박 — 학습 지원용 멀티모달 AI 추론 파이프라인 (해커톤 우수상)
- **기간 / 성과:** 2026.07 | 하나금융×SKT FLY AI 해커톤 **우수상**
- **코드 & 문서:** [정리 폴더](../projects/ddobak-ai/README.md) · [AI](https://github.com/Tech4Good-Team6-Jude/AI) · [BE](https://github.com/Tech4Good-Team6-Jude/BE) · [FE](https://github.com/Tech4Good-Team6-Jude/FE)
- **핵심:** EasyOCR, faster-whisper, edge-tts, Gemini API를 독립 추론 서버(FastAPI)로 모듈화하고, `mock/real` 추상화 및 구조화 프롬프트로 제한 시간 내 재현 가능한 프로토타입 구축.

---

## 기반 전공 실습 (반도체 소자·회로)
- **Sentaurus TCAD:** MOSFET(4μm, 2μm → 50nm 스케일링)의 `Vth`, `DIBL(약 63mV/V)`, `SS`, 단채널 효과 및 더블게이트 완화 분석, PN 접합 내부 전위·Zener 항복 전압 이론식 대조.
- **회로 설계·계측:** Cadence Virtuoso 회로 시뮬레이션, 오실로스코프 실측 데이터의 MATLAB 분석.
