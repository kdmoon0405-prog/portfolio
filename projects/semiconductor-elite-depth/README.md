# Short-Range Distance Measurement on Smartphones Using Monocular Depth Estimation

> 서강대학교 차세대반도체 전공 `EEE4185 엘리트프로젝트` (반도체 엘리트 프로젝트, 2025.09 – 2025.12)  
> **지도교수:** 강석주 교수 (VDSLab) | **팀 구성:** 강석주 2팀 (팀장 문경돈, 팀원 조선민·최재연)  
> **성과:** 서강대학교 전자공학과 학술제 **장려상** · **KCS 2026 (한국반도체학술대회) 포스터 발표**  
> **포스터 제목:** *Enhancing Monocular Distance Accuracy by Relative Depth Scaling and Intrinsic Parameter Estimation*

---

## 1. 연구 배경 및 목표
스마트폰 등 모바일 기기에서 전용 깊이 센서(LiDAR, ToF) 없이 **단일 RGB 카메라만으로 0.4–2.0m 근거리 절대 거리를 측정**하는 소프트웨어 기반 기법을 구현했습니다. Depth Anything V2(ONNX)의 상대 깊이 출력 `z_raw`와 줄자 실측 거리 사이의 관계를 실험 기반 비선형 역함수 모델로 캘리브레이션해 기존 대비 오차를 30% 이상 개선하는 것을 목표로 설정했습니다.

## 2. 방법론
1. **카메라 내참수 추정:** Galaxy S22 후면 카메라(삼각대 고정)와 7×10 체커보드로 OpenCV 내참수 추정 (**RMS reprojection error 3.6 mm**).
2. **실측 데이터 구축:** 0.3–2.0m 구간 지점별 10장 촬영(보고서 130장 / 포스터 10cm 단위 180장), 줄자 실측 정답 거리 기록 및 21×21 ROI 중앙값 `z_med` 추출(0.3m 초근접 구간은 그림자·포커스 이탈로 제외).
3. **비선형 역함수 모델:** 카메라 투영의 `1/Z` 역비례 특성을 반영한 `d = a / (z_med + b) + c`를 비선형 최소제곱법으로 적합.

## 3. 정량 실험 결과

### 3.1 보정 전(Uncalibrated) vs 제안 모델(Calibrated) — 0.4–2.0m 테스트셋 (KCS 포스터 기준)

| 평가 지표 | 기존 모델 (Uncalibrated) | 제안 모델 (Calibrated) | 개선율 |
| :--- | :---: | :---: | :---: |
| **평균 절대 오차 (MAE)** | 15.1 cm (0.1509 m) | **8.0 cm (0.0796 m)** | **약 47% 감소** |
| **제곱 평균 오차 (RMSE)** | 27.3 cm (0.273 m) | **10.4 cm (0.104 m)** | **약 62% 감소** |
| **최대 오차 (Max Error)** | 79.9 cm | **20.1 cm** | **약 75% 감소** |

- **선형 vs 비선형 비교 (캘리브레이션 셋, 보고서 기준):** 선형 MAE 14.359 cm → 비선형 역함수 MAE **5.031 cm** (**약 65% 오차율 감소**, RMSE 5.779 cm, Max 9.340 cm).
- **Metric Depth 대비 평균 오차율 (11개 거리 테스트셋):** 기존 Metric Depth 19.09% → 제안 모델 **8.19%**.

![Calibration Curve](./figures/calibration_curve.png)
![Test Set Evaluation](./figures/testset_evaluation.png)

## 4. 코드 및 폴더 구조

```text
semiconductor-elite-depth/
├── src/
│   ├── calibration.py               # 체커보드 내참수 추정, 21×21 ROI 중앙값, 선형/비선형 역함수 피팅, 3D 거리 계산
│   └── evaluate.py                  # 실측 CSV 기반 모델 적합·지표 검증 및 결과 그래프 재생성
├── data/
│   ├── calibration_samples.csv      # 0.4–2.0m 12개 거리 실측 (gt_d_m, z_raw) 데이터
│   └── testset_results.csv          # 11개 테스트 이미지 거리별 예측·오차 데이터
├── notebooks/
│   └── interactive_distance_viewer.ipynb  # 리팩토링된 인터랙티브 3D 거리 측정 노트북
└── figures/
    ├── calibration_curve.png
    └── testset_evaluation.png
```

### 재현 실행 방법
```bash
pip install numpy scipy matplotlib opencv-python
python src/evaluate.py
```
