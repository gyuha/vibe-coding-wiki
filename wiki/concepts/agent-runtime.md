---
title: Agent Runtime
type: concept
tags: [agents, runtime, tools, loop]
sources: [2026-04-07-claude-code-leak-7-prompt-principles.md]
updated: 2026-04-07
---

# Agent Runtime

Agent runtime은 모델이 답변만 생성하는 것이 아니라 도구 선택, 실행, 결과 반영을 반복하는 실행 루프 전체를 뜻한다.

## 내용

이 소스는 Claude Code를 일반 채팅창과 다르게 봐야 한다고 강조한다. 사용자 요청을 받은 뒤 어떤 도구를 쓸지 판단하고, 권한을 확인하고, 도구 실행 결과를 다시 모델에 주입한 뒤, 더 이상 도구가 필요 없을 때까지 이 과정을 반복하는 구조가 핵심이라는 설명이다.

이 관점은 지시 방식도 바꾼다. 단일 거대 프롬프트보다 조사, 계획, 실행, 검증을 나눈 작업 단위가 더 잘 맞고, 도구 사용 가능성과 실패 조건, 검증 기준을 함께 적는 편이 실제 런타임과 정합적이다.

따라서 agent runtime 개념은 프롬프트를 문장 작성 문제가 아니라 실행 제어 문제로 바꾼다. 무엇을 말하게 할지보다 어떤 순서로 도구를 쓰게 하고, 언제 멈추게 하며, 무엇을 확인하고 보고하게 할지가 더 중요해진다.

## 관련 페이지

- [[entities/claude-code]] - 이 개념이 실제로 구현된 대표 런타임이다.
- [[concepts/prompt-constraints]] - 런타임 안에서 행동 범위를 좁히는 지시 방식이다.
- [[concepts/verification-gate]] - 런타임이 최종 완료를 선언하기 전에 거쳐야 할 확인 절차다.
- [[concepts/context-budgeting]] - 런타임이 반복 턴에서 소비하는 컨텍스트와 도구 비용을 관리하는 관점이다.
- [[sources/2026-04-07-claude-code-leak-7-prompt-principles]] - 이 개념을 설명한 원본 소스다.

## 출처

- `raw/2026-04-07-claude-code-leak-7-prompt-principles.md` - Claude Code를 도구 호출과 권한 확인 루프를 갖는 에이전트 런타임으로 설명한다.
