---
title: Harness Design
type: concept
tags: [workflow, harness, domain-knowledge, automation]
sources: [2026-04-07-claude-code-video-automation.md, 2026-04-07-claude-code-leak-7-prompt-principles.md]
updated: 2026-04-07
---

# Harness Design

Harness design은 도메인 지식과 운영 규칙을 작업 순서, 산출물, 역할 분담 구조로 번역하는 설계 작업이다.

## 내용

한 소스의 핵심 교훈은 좋은 결과가 특정 모델 하나에서 나오지 않았다는 점이다. 발표자는 유튜브 훅, CTR, 대본 구조, 레퍼런스 분석 방법 같은 도메인 지식을 먼저 학습했고, 그 이해를 에이전트 역할과 체크리스트, 중간 산출물 파일, 편집 명세 생성 규칙으로 구조화했다고 설명한다.

다른 소스는 이 하네스 설계를 더 미시적으로 보여 준다. 해야 할 일과 하지 말아야 할 일을 같이 적는 제약, 완료 보고 전에 검증을 강제하는 게이트, 중요한 규칙을 반복 배치하는 방식, 스킬 설명 길이와 컨텍스트 오염까지 고려하는 예산 설계가 모두 하네스 일부라는 것이다.

따라서 병목은 "더 좋은 모델을 고르는 일"보다 "무엇을 어떤 순서로, 어떤 파일 산출물로, 어떤 기준으로 검수할지 정의하는 일"에 가깝다. 자막 타이밍 정합성, 비용 통제, 인트로에 영상 리소스를 집중하는 전략뿐 아니라 검증 불가 선언 규칙과 서브에이전트 경계 유지 역시 하네스 설계에 포함된다.

이 개념은 특히 인간이 수행하던 편집 단계를 프로젝트 명세 파일 생성 문제로 환원하는 부분에서 잘 드러난다. 절차를 명세화할 수 있으면 자동화 범위가 급격히 넓어진다.

## 관련 페이지

- [[concepts/agent-orchestration]] - 하네스 설계가 실제로 구현된 분업 구조다.
- [[concepts/agent-runtime]] - 하네스가 실제 실행되는 도구 호출 루프 관점이다.
- [[concepts/prompt-constraints]] - 하네스 안에서 행동 범위를 좁히는 규칙 설계다.
- [[concepts/verification-gate]] - 하네스가 완료 주장을 통제하는 방식이다.
- [[concepts/context-budgeting]] - 하네스가 턴 비용과 서브에이전트 경계를 관리하는 방식이다.
- [[concepts/video-automation-pipeline]] - 하네스 설계가 적용된 전체 단계형 흐름이다.
- [[entities/claude-code]] - 설계된 하네스를 실행하는 도구다.
- [[entities/capcut]] - 편집 절차를 명세 파일 생성 문제로 바꾼 대표 사례다.
- [[sources/2026-04-07-claude-code-video-automation]] - 하네스 설계 중요성을 직접 드러내는 원본 사례다.
- [[sources/2026-04-07-claude-code-leak-7-prompt-principles]] - 하네스의 지시·검증·예산 설계를 구체적으로 보여 주는 원본 사례다.

## 출처

- `raw/2026-04-07-claude-code-video-automation.md` - 병목이 모델이 아니라 하네스 설계와 운영 구조라는 점을 반복해서 설명한다.
- `raw/2026-04-07-claude-code-leak-7-prompt-principles.md` - 프롬프트 제약, 검증 게이트, 턴 예산, 스킬 예산, 컨텍스트 경계를 하네스 설계의 일부로 보여 준다.
