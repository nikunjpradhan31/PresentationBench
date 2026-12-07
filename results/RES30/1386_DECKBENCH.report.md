# Evaluation Report — 1386_DECKBENCH

- paper_id: 1386
- profile_id: RES30
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:59:42.755873Z
- model: glm-5.3-flash | reference_hash: 6e2837f27994
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.700 |
| Essential claim recall | 0.444 |
| Unweighted required coverage | 0.694 |
| EG (evidence grounding, gated) | 0.250 |
| SF (scientific faithfulness) | 0.987 |
| Critical errors | 1 |
| Depth fit | 0.967 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.992 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.250 |
| Redundancy ratio (5-gram overlap) | 0.008 |
| Information density | 0.555 |
| Words / slide | 66.571 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.600 |
| Visual quality | 0.500 |
| CA (comprehension answerability) | 0.583 |
| CA delta (deck - prior) | 0.583 |

- required claims: 18 | evidence claims: 4 | assertions: 39
- slides: 14 (max 25)
- target w/s: 120.0 | word_count: 932.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2] critical=False
- C02: verdict=partial score=0.5 depth=2 slides=[2, 3] critical=True
  - missing: single time-boundary annotation limitation, cataract-only domain qualification, Cataract-1K having 1,000 videos complicates '≤100' claim
- C03: verdict=complete score=1.0 depth=3 slides=[3, 4] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[3, 4] critical=False
- C05: verdict=partial score=0.5 depth=2 slides=[4, 6, 7] critical=False
  - missing: annotation workflow details (standardization, filtering, secondary verification)
- C06: verdict=partial score=0.5 depth=3 slides=[6] critical=False
  - missing: text-based search algorithm characterization, speed/corpus rationale
- C08: verdict=partial score=0.5 depth=3 slides=[7] critical=False
  - missing: one primary / multiple secondary rule per video
- C09: verdict=partial score=0.5 depth=3 slides=[7] critical=False
  - missing: reference textbook basis, consensus/multiple-agreements rationale
- C10: verdict=complete score=1.0 depth=3 slides=[3, 8] critical=False
  - missing: avg untrimmed duration 337s
- C11: verdict=partial score=0.5 depth=3 slides=[9] critical=False
  - missing: exact split counts for videos and phase/operation segments, primary-surgery-only recognition qualification
- C12: verdict=partial score=0.5 depth=3 slides=[10] critical=False
  - missing: glaucoma accuracy 53.5%, corneal Top-5 88.6%, explicit highest claim for corneal metrics
- C13: verdict=partial score=0.5 depth=3 slides=[10] critical=False
  - missing: operation cataract Top-5 93.8%, operation corneal Top-5 85.2%, explicit best-in-all-categories statement, glaucoma best performance
- C15: verdict=partial score=0.5 depth=3 slides=[11] critical=False
  - missing: mAP at IoU 0.5 and 0.7, TriDet SlowFast 61.3% at IoU 0.1
- C16: verdict=partial score=0.5 depth=3 slides=[11] critical=False
  - missing: Kinetics 400 explicit attribution in the anticipation result, 'generally' hedge
- C17: verdict=partial score=0.5 depth=3 slides=[] critical=True
  - missing: 25 fps frame extraction, TV-L1 optical flow, I3D ImageNet pretrained fine-tuning, 100 interpolated features, 2048-d concatenated embeddings
- C18: verdict=complete score=1.0 depth=3 slides=[13] critical=False
  - missing: watermarks specifically
- C19: verdict=complete score=1.0 depth=3 slides=[13, 4] critical=False
- C20: verdict=complete score=1.0 depth=2 slides=[9, 14] critical=False

## Evidence diagnostics

- C12: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[10]
- C13: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[10]
- C15: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[11]
- C16: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11, 12]

## Faithfulness diagnostics

- [supported] Surgical video analysis is critical for robotic surgery, telesurgery, and AI-assisted ophthalmology
- [supported] Current datasets are limited by small scale (≤100 videos), limited surgery/phase diversity, coarse-grained annotations, 
- [supported] CATARACTS contains 50 videos and 19 phases
- [supported] CatRelDet contains 21 videos and 4 phases
- [supported] Cataract-1K contains 1,000 videos and 12 phases
- [supported] OphNet contains 2,278 videos (284.8 hours), 20× larger than existing benchmarks
- [supported] OphNet covers 66 surgery types (13 cataract, 14 glaucoma, 39 corneal)
- [supported] OphNet includes 102 phases and 150 operations
- [supported] OphNet has hierarchical time-localized annotations
- [supported] OphNet annotations are at surgery → phase → operation levels with average 22 operations per video
- [supported] OphNet was annotated by 10 experienced ophthalmologists plus 5 with ophthalmic experience, with unified label definition
- [supported] Videos enable training, skill assessment, and workflow analysis and require temporal/spatial/contextual analysis
- [supported] Weakly-supervised learning uses coarse labels (video-level/partial) to reduce annotation cost, critical for surgical vid
- [supported] YouTube was used as the primary data source to avoid privacy issues
- [supported] Search used keywords and synonyms (e.g., cataract: PHACO, IOL, ECCE) targeting cataract/glaucoma/corneal surgeries
- [supported] Preprocessing filtered low-res, black-and-white, and non-human-eye videos; screening by 5 professionals then 6 ophthalmo
- [supported] Surgery classification (primary cataract/glaucoma/corneal + secondary surgeries) was annotated by 8 ophthalmologists
- [supported] Localization was annotated at surgery → phase → operation levels with time-boundary annotations by 15 ophthalmologists, 
- [supported] OphNet totals 2,278 videos (284.8 hours) with 13 cataract, 14 glaucoma, and 39 corneal surgeries, 102 phases, and 150 op
- [supported] 77% of OphNet videos are HD (≥1280×720)
- [supported] 523 videos have localization annotations comprising 7,320 phase instances and 9,795 operation instances (51.2 hours), wi
- [supported] Four tasks are evaluated: primary surgery presence recognition (untrimmed), phase & operation recognition (trimmed), pha
- [supported] Baselines include I3D, SlowFast, X3D, MViT V2, X-CLIP, and ViFi-CLIP; setup is 70% train, 10% val, 20% test
- [supported] X-CLIP achieves best surgery presence Top-1 of 58.9% (cataract 60.6%, cornea 61.4%)
- [supported] ViFi-CLIP achieves best phase recognition Top-1 of 75.9% (cataract)
- [supported] ViFi-CLIP achieves best operation recognition Top-1 of 75.1% (cataract) and 83.7% (cornea)
- [supported] More input frames (32 vs 16) generally improves recognition performance
- [supported] TriDet + SwinViviT achieves best phase localization with Avg. mAP 50.4% (61.0% at IoU=0.1, 57.1% at IoU=0.3)
- [supported] MViT V2* achieves best phase anticipation with Avg. Top-1 48.2%; pretrained models outperform random initialization
- [supported] ViFi-CLIP/X-CLIP outperform CNNs for recognition tasks
- [supported] Hierarchical annotations enable better model interpretability
- [CRITICAL] Pretraining on Kinetics 400 improves all tasks
  - category: scope_expansion
- [supported] More observed data (higher ratio) improves anticipation
- [supported] Models focus on surgical instruments and the eye area (Fig. 4)
- [supported] Dataset has YouTube-related bias (subtitles, additional windows, Fig. 2); real-world complexity aids generalization but 
- [supported] Annotation has regional terminology differences (e.g., anterior vs pars plana vitrectomy); mitigation via unified defini
- [supported] OphNet is the largest and most diverse ophthalmic surgical benchmark, with 2,278 videos (284.8h), 66 surgeries, 102 phas
- [supported] OphNet enables four key tasks with robust baselines and promotes AI integration in ophthalmic surgery
- [supported] Code and dataset are available at https://minghu0830.github.io/OphNet-benchmark/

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
