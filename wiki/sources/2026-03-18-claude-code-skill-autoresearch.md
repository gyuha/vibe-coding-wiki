---
title: Claude Code 스킬을 직접 고치지 마세요: Autoresearch로 자동화하는 AI 에이전트 성능 개선
type: source
tags: [claude-code, skills, automation]
sources: [2026-03-18-claude-code-skill-autoresearch.md]
updated: 2026-04-07
---

# Claude Code 스킬을 직접 고치지 마세요: Autoresearch로 자동화하는 AI 에이전트 성능 개선

안드레이 카파시의 Autoresearch 개념을 Claude Code 스킬 개선에 적용하여, 사람이 직접 프롬프트를 수정하는 대신 데이터와 지표 기반으로 성능을 자동 최적화하는 워크플로우를 살펴봅니다.

## 내용

안드레이 카파시의 Autoresearch 개념을 Claude Code 스킬 개선에 적용하여, 사람이 직접 프롬프트를 수정하는 대신 데이터와 지표 기반으로 성능을 자동 최적화하는 워크플로우를 살펴봅니다.

이 소스는 사례 기반 워크플로우 문서다.
핵심 주제는 claude-code, skills, automation 등이다.
주요 섹션은 안드레이 카파시의 Autoresearch와 Claude Code 스킬의 만남, 왜 직접 고치면 안 되는가? (객관적 지표와 반복 실험의 중요성), 5분 평가 루프와 이진 결정 시스템, 실전 적용 포인트 등으로 구성되어 있다.
Claude Code를 사용하다 보면 스킬(Skill)이 기대만큼 동작하지 않아 답답할 때가 있습니다. 흔히 "70/30"의 법칙이라고 부르는, 70%는 잘하지만 나머지 30%에서 삐끗하는 불확실성 때문입니다. 이때 많은 개발자가 직접 프롬프트를 수정하며 시행착오를 겪지만, 이는 오히려 다른 케이스에서 성능을 떨어뜨리는 부작용을 낳기도 합니다. 이번 글에서는 안드레이 카파시(Andrej Karpathy)의 **Autoresearch** 개념을 빌려와, Claude Code 스킬을 데이터와 지표 기반으로 자동 개선하는 영리한 접근법을 정리해 보겠습니다.[^1][^2]

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[concepts/automation-workflows]] - 수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.
- [[concepts/skills]] - 반복 작업을 재사용 가능한 운영 규칙으로 묶는 단위다.

## 출처

- `raw/2026-03-18-claude-code-skill-autoresearch.md` - 안드레이 카파시의 Autoresearch 개념을 Claude Code 스킬 개선에 적용하여, 사람이 직접 프롬프트를 수정하는 대신 데이터와 지표 기반으로 성능을 자동 최적화하는 워크플로우를 살펴봅니다.
