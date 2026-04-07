---
title: Claude Code
type: entity
tags: [tool, agentic-coding, orchestration, workflow]
sources: [2026-04-07-claude-code-video-automation.md, 2026-04-07-claude-code-leak-7-prompt-principles.md]
updated: 2026-04-07
---

# Claude Code

이 위키에서 Claude Code는 역할 분리형 자동화 하네스를 실행하는 오케스트레이션 환경이자, 도구 호출 루프를 가진 에이전트 런타임으로 등장한다.

## 내용

한 소스에서 Claude Code는 `유튜브 PD` 같은 상위 스킬 아래에서 여러 에이전트를 조율하는 기반으로 설명된다. 레퍼런스 분석, 전략 수립, 대본 생성, 장면 설계, 음성 생성, 편집 준비를 한 세션에 몰아넣기보다 단계별로 나누고 결과물을 markdown 파일로 남겨 다음 단계에 전달하는 방식이 핵심이다.

다른 소스는 Claude Code를 챗봇보다 에이전트 런타임으로 보는 편이 정확하다고 설명한다. 사용자 요청을 받은 뒤 도구 선택, 권한 확인, 실행 결과 주입, 추가 도구 필요 여부 판단을 반복하는 구조이므로, 프롬프트도 조사, 실행, 검증, 보고를 나눠 설계해야 한다는 것이다.

이 두 사례를 함께 보면 Claude Code는 "잘 쓰는 프롬프트"보다 워크플로우 엔진에 가깝다. 긴 작업을 분해하고 순서와 역할을 고정하면 출력 품질 저하와 컨텍스트 혼선을 줄일 수 있고, 완료 보고 전 검증, 중요 규칙 반복, 스킬 설명 예산 관리, 서브에이전트 경계 유지 같은 운영 원칙도 성능에 직접 영향을 준다.

결국 Claude Code 자체보다 그 위에 얹는 하네스가 중요하다는 점은 동일하다. 도메인 지식, 툴 선택 규칙, 검증 게이트, 컨텍스트 예산 전략이 먼저 정의되고, Claude Code는 그 규칙을 따라 실행하는 계층으로 쓰인다.

## 관련 페이지

- [[sources/2026-04-07-claude-code-video-automation]] - 이 엔티티가 어떻게 활용되는지 설명하는 원본 요약이다.
- [[sources/2026-04-07-claude-code-leak-7-prompt-principles]] - 이 엔티티의 내부 지시 방식과 운영 원칙을 다루는 원본 요약이다.
- [[concepts/agent-runtime]] - Claude Code를 도구 호출 루프로 이해하는 개념이다.
- [[concepts/agent-orchestration]] - 여러 에이전트와 단계별 파일 산출물로 Claude Code 작업을 구조화하는 패턴이다.
- [[concepts/prompt-constraints]] - Claude Code에 안정적인 행동 제약을 거는 프롬프트 설계 원칙이다.
- [[concepts/verification-gate]] - 완료 선언 전에 실행과 테스트 확인을 강제하는 원칙이다.
- [[concepts/context-budgeting]] - Claude Code 세션의 컨텍스트와 스킬 예산, 서브에이전트 경계를 관리하는 개념이다.
- [[concepts/video-automation-pipeline]] - Claude Code가 적용된 영상 제작 파이프라인이다.
- [[concepts/harness-design]] - Claude Code 위에 어떤 규칙과 절차를 얹었는지가 성능을 좌우한다는 관점을 정리한다.

## 출처

- `raw/2026-04-07-claude-code-video-automation.md` - `유튜브 PD` 스킬과 다수의 에이전트를 조합해 전체 영상 제작 흐름을 조율하는 사례를 설명한다.
- `raw/2026-04-07-claude-code-leak-7-prompt-principles.md` - Claude Code를 에이전트 런타임으로 보고, 검증 게이트와 컨텍스트 예산 같은 내부 운영 원칙을 설명한다.
