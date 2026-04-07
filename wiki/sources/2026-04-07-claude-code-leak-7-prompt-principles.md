---
title: 유출된 Claude Code 소스에서 읽은 7가지 프롬프트 원칙
type: source
tags: [claude-code, prompt-engineering, context-engineering, verification, skills]
sources: [2026-04-07-claude-code-leak-7-prompt-principles.md]
updated: 2026-04-07
---

# 유출된 Claude Code 소스에서 읽은 7가지 프롬프트 원칙

Claude Code 유출 소스를 기술 복제 대상이 아니라 에이전트 지시 방식의 사례로 읽어낸 7가지 프롬프트·컨텍스트 설계 원칙을 정리한 소스다.

## 내용

이 소스는 Claude Code를 채팅 UI가 아니라 도구 호출 루프를 가진 에이전트 런타임으로 이해해야 한다는 전제에서 출발한다. 이 관점 위에서 발표자는 DO & DON'T를 함께 적기, 검증 불가를 명시하게 하기, 정말 중요한 규칙을 반복 배치하기 같은 프롬프트 설계 규칙을 설명한다.

중간 원칙들은 출력 문구보다 작업 순서와 비용 구조를 다룬다. 읽기와 쓰기를 턴 단위로 분리하고, 병렬 가능한 읽기 도구와 순차 처리해야 할 수정 도구를 구분하며, 컨텍스트에 올린 파일이 매 턴 다시 비용으로 반영된다는 점을 강조한다. 또한 사고 과정은 내부 품질 향상에 활용하되 최종 출력에서는 숨기는 구조가 소개된다.

후반부는 스킬 설명 예산과 포크 에이전트 경계 관리에 집중한다. 스킬 description 토큰이 제한되어 있어 사용자 스킬이 많아질수록 설명이 잘릴 수 있고, 포크 작업 로그를 다시 메인 컨텍스트로 끌어오면 분리의 이점이 사라진다는 점이 핵심 교훈으로 제시된다.

전체적으로 이 소스는 좋은 에이전트 활용이 더 장황한 프롬프트가 아니라, 행동 제약, 검증 게이트, 반복 리마인더, 턴 예산, 스킬 예산, 컨텍스트 경계 같은 운영 설계에서 나온다고 주장한다.

## 관련 페이지

- [[entities/claude-code]] - 이 소스가 분석 대상으로 삼는 에이전트 런타임이다.
- [[concepts/agent-runtime]] - Claude Code를 채팅창보다 도구 호출 루프로 이해하는 전제를 설명한다.
- [[concepts/prompt-constraints]] - DO & DON'T와 반복 배치처럼 행동 범위를 좁히는 프롬프트 원칙을 정리한다.
- [[concepts/verification-gate]] - 완료 보고 전에 검증을 강제하는 설계 원칙을 다룬다.
- [[concepts/context-budgeting]] - 턴 예산, 스킬 예산, 컨텍스트 오염을 함께 관리하는 관점을 정리한다.
- [[concepts/harness-design]] - 위 원칙들이 하네스 설계로 어떻게 연결되는지 설명한다.

## 출처

- `raw/2026-04-07-claude-code-leak-7-prompt-principles.md` - Claude Code 유출 소스를 바탕으로 프롬프트 제약, 검증, 반복, 턴 예산, 스킬 예산, 컨텍스트 경계 원칙을 설명한다.
