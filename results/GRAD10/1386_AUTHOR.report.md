# Evaluation Report — 1386_AUTHOR

- paper_id: 1386
- profile_id: GRAD10
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:38:55.660268Z
- model: glm-5.3-flash | reference_hash: 6e2837f27994
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.289 |
| Essential claim recall | 0.333 |
| Unweighted required coverage | 0.250 |
| EG (evidence grounding, gated) | 0.000 |
| SF (scientific faithfulness) | 0.906 |
| Critical errors | 1 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.444 |
| Redundancy ratio (5-gram overlap) | 0.011 |
| Information density | 0.610 |
| Words / slide | 91.444 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.600 |
| CA (comprehension answerability) | 0.208 |
| CA delta (deck - prior) | 0.208 |

- required claims: 18 | evidence claims: 4 | assertions: 16
- slides: 9 (max 10)
- target w/s: 150.0 | word_count: 823.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[2] critical=False
- C02: verdict=complete score=1.0 depth=2 slides=[2] critical=False
  - missing: specific dataset example counts (CATARACTS 50, CatRelDet 21)
- C03: verdict=partial score=0.5 depth=1 slides=[4, 5] critical=True
  - missing: 2,278 videos, 66 surgery types, 102 phases, 150 operations, 285 hours, 20 times larger than largest benchmark
- C04: verdict=complete score=1.0 depth=2 slides=[3, 9] critical=False
- C05: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 10 ophthalmologists, 5 other annotators, annotation verification process
- C06: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: YouTube source, keyword search, cataract/glaucoma/corneal targeting
- C08: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: primary categories, one primary but multiple secondary surgeries per video
- C09: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: textbook basis, complete linkage boundary merging
- C10: verdict=partial score=0.5 depth=1 slides=[4, 5] critical=True
  - missing: all detailed statistics including video counts and instance counts
- C11: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: split ratios, 1,449/205/424 videos, 5,024/730/1,566 phase segments, 6,856/975/1,964 operation segments
- C12: verdict=missing score=0.0 depth=0 slides=[6] critical=False
  - missing: 58.9% overall Top-1, 60.6% cataract, 53.5% glaucoma, 61.4%/88.6% corneal
- C13: verdict=missing score=0.0 depth=0 slides=[6] critical=False
  - missing: 75.9% phase cataract Top-1, 75.1%/93.8% operation cataract, 83.7%/85.2% corneal
- C15: verdict=missing score=0.0 depth=0 slides=[7] critical=False
  - missing: 50.4% average mAP, 61.0/57.1/47.1/33.1 per-IoU mAPs, 61.3% SlowFast at IoU 0.1
- C16: verdict=missing score=0.0 depth=0 slides=[7] critical=False
  - missing: 48.2% average Top-1 accuracy, Kinetics 400 pretraining comparison
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 25 fps, TV-L1 optical flow, fine-tuned I3D, 100 features, 2048-d embeddings
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: YouTube video artifacts, dataset bias discussion
- C19: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: annotation bias discussion, unified definitions
- C20: verdict=partial score=0.5 depth=1 slides=[4] critical=False
  - missing: surgical documentation, education, training applications

## Evidence diagnostics

- C12: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[6]
- C13: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[6]
- C15: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[7]
- C16: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[7]

## Faithfulness diagnostics

- [supported] OphNet is a large-scale video benchmark for ophthalmic surgical workflow understanding (ECCV 2024).
- [supported] Bar et al. showed networks like I3D that use spatiotemporal convolutions require a relatively extensive dataset for effe
- [supported] I3D achieves accuracy exceeding 80% when trained on 100 videos, with progressive improvement as sample size surpasses 70
- [supported] The majority of surgical video datasets contain no more than 100 videos, which can lead to underfitting or overfitting a
- [supported] Current video benchmarks often include only a single type of surgical label and a few phases, not reflecting the real cl
- [supported] Current benchmarks use single-boundary annotation, annotating only designated phases and ignoring phase continuity in op
- [supported] Current benchmarks have a uniform domain, whose uniform style is not conducive to testing domain generalization.
- [partial] OphNet provides temporal boundary annotations at both the surgery and phase levels, including PHACO + IOL implantation a
  - category: omitted_qualifier
- [CRITICAL] OphNet covers more comprehensive surgery, phase, and operation categories, collects 204.8 hours of videos, and enables r
- [supported] OphNet demonstrates considerable competitiveness in both scale and richness of labels compared to other workflow dataset
- [supported] OphNet is the largest real-world video dataset for ophthalmic surgical workflow understanding, with the highest number o
- [supported] Per-class Top-1 and Top-5 accuracies were reported for primary surgery presence recognition (untrimmed videos) and phase
- [supported] Attention map visualizations of ViFi-CLIP were produced on four OphNet test examples for phase recognition.
- [supported] For phase detection, ActionFormer and TriDet were evaluated with three backbones, reporting mAP at IoU thresholds [0.1:0
- [supported] For phase anticipation, top-1 accuracy was reported at observation ratios [0.1:0.2:0.9].
- [supported] TriDet phase localization results were visualized against groundtruth phases.

## Comprehension QA

- [question_only] Q01: grade=0.0 grounded=False
- [question_only] Q02: grade=0.0 grounded=False
- [question_only] Q03: grade=0.0 grounded=False
- [question_only] Q04: grade=0.0 grounded=False
- [question_only] Q05: grade=0.0 grounded=False
- [question_only] Q06: grade=0.0 grounded=False
- [question_only] Q07: grade=0.0 grounded=False
- [question_only] Q08: grade=0.0 grounded=False
- [question_only] Q09: grade=0.0 grounded=False
- [question_only] Q10: grade=0.0 grounded=False
- [question_only] Q11: grade=0.0 grounded=False
- [question_only] Q12: grade=0.0 grounded=False
