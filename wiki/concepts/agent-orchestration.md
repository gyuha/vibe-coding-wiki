---
title: Agent Orchestration
type: concept
tags: [agents, orchestration, workflow, markdown-artifacts]
sources: [2026-04-07-claude-code-video-automation.md]
updated: 2026-04-07
---

# Agent Orchestration

Agent orchestration은 큰 작업을 여러 역할로 분해하고, 오케스트레이터가 순서와 책임을 관리하는 패턴이다.

## 내용

이 소스에서 오케스트레이션의 중심은 `유튜브 PD` 같은 상위 스킬이다. 상위 스킬은 레퍼런스 분석, 전략 수립, 대본 작성, TTS, 장면 설계, 편집, 업로드 준비 같은 하위 작업을 각각 다른 에이전트에 배분한다.

중요한 구현 포인트는 에이전트 간 맥락 전달을 대화 기억에만 의존하지 않는다는 점이다. 각 단계 결과를 markdown 파일로 저장해 다음 에이전트가 읽게 만들면, 컨텍스트 길이 문제와 작업 누락을 줄이면서 재실행도 쉬워진다.

이 패턴은 장문의 결과물 품질 관리에도 유리하다. 소스는 긴 대본을 한 번에 쓰게 하면 뒤로 갈수록 품질이 흐려지기 쉬워서, 기획과 검수, 파트별 집필을 분리했다고 설명한다.

## 관련 페이지

- [[entities/claude-code]] - 오케스트레이션 패턴이 실제로 실행되는 환경이다.
- [[concepts/video-automation-pipeline]] - 오케스트레이션이 적용된 구체적 사례다.
- [[concepts/harness-design]] - 오케스트레이션 규칙과 작업 순서를 설계하는 상위 개념이다.
- [[sources/2026-04-07-claude-code-video-automation]] - 이 패턴을 설명한 원본 소스다.

## 출처

- `raw/2026-04-07-claude-code-video-automation.md` - `유튜브 PD` 스킬, 다중 에이전트 분업, 단계별 markdown 산출물 전달 구조를 설명한다.
