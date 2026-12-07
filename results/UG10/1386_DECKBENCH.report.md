# Evaluation Report — 1386_DECKBENCH

- paper_id: 1386
- profile_id: UG10
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:24:32.435652Z
- model: glm-5.3-flash | reference_hash: 6e2837f27994
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.878 |
| Essential claim recall | 0.667 |
| Unweighted required coverage | 0.889 |
| EG (evidence grounding, gated) | 0.250 |
| SF (scientific faithfulness) | 0.987 |
| Critical errors | 1 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 0.500 |
| Audience adaptation | 0.875 |
| Budget compliance | 0.714 |
| Weighted claim efficiency (w/slide) | 2.821 |
| Redundancy ratio (5-gram overlap) | 0.008 |
| Information density | 0.444 |
| Words / slide | 66.571 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.600 |
| Visual quality | 0.500 |
| CA (comprehension answerability) | 0.583 |
| CA delta (deck - prior) | 0.583 |

- required claims: 18 | evidence claims: 4 | assertions: 39
- slides: 14 (max 10)
- target w/s: 150.0 | word_count: 932.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[2] critical=False
- C02: verdict=complete score=1.0 depth=1 slides=[2, 3] critical=False
  - missing: 'almost all cataract only' rationale not shown, but 'uniform domain' conveys the meaning
- C03: verdict=complete score=1.0 depth=2 slides=[3, 4] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[3, 4, 12] critical=False
- C05: verdict=complete score=1.0 depth=2 slides=[4] critical=False
  - missing: Workflow details (definition standardization, filtering, secondary verification) not itemized but core proposition conveyed
- C06: verdict=complete score=1.0 depth=2 slides=[6] critical=False
- C08: verdict=complete score=1.0 depth=2 slides=[7] critical=False
  - missing: Explicit one-primary/many-secondary rule not stated verbatim
- C09: verdict=complete score=1.0 depth=2 slides=[7] critical=False
  - missing: Textbook source (Ophthalmic Surgery: Principles and Practice) not referenced on slides
- C10: verdict=complete score=1.0 depth=2 slides=[3, 8] critical=False
  - missing: Average untrimmed duration (337s) not shown; non-material detail
- C11: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: All specific split counts for videos, phase segments, and operation segments
- C12: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: Glaucoma Top-1 53.5% and 'leading in glaucoma' claim; corneal Top-5 88.6%
- C13: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: Operation cataract Top-5 93.8%; corneal Top-5 85.2%; phase-recognition leadership in glaucoma and corneal
- C15: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: mAP at IoU 0.5 and 0.7; TriDet+SlowFast 61.3% at IoU 0.1 detail
- C16: verdict=complete score=1.0 depth=2 slides=[11, 12] critical=False
- C17: verdict=complete score=1.0 depth=0 slides=[] critical=False
- C18: verdict=complete score=1.0 depth=1 slides=[13] critical=False
  - missing: Watermarks not explicitly listed (subtitles/windows are, and 'etc.' spirit preserved)
- C19: verdict=complete score=1.0 depth=1 slides=[13] critical=False
- C20: verdict=complete score=1.0 depth=1 slides=[9, 14, 5] critical=False
  - missing: Specific mention of documentation and education not explicit on conclusion slide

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
