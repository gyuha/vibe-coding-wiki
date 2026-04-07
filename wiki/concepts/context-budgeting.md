---
title: Context Budgeting
type: concept
tags: [context, token-budget, skills, subagents]
sources: [2026-04-07-claude-code-leak-7-prompt-principles.md]
updated: 2026-04-07
---

# Context Budgeting

Context budgeting은 턴마다 다시 소비되는 컨텍스트, 스킬 설명 예산, 서브에이전트 경계를 함께 관리하는 운영 관점이다.

## 내용

이 소스는 파일을 많이 읽히는 것 자체가 매 턴 비용과 품질에 영향을 준다고 본다. 그래서 읽기와 쓰기를 턴 단위로 나누고, 안전한 검색·읽기 도구는 병렬화하되 수정과 실행은 더 신중하게 순차 처리하는 전략이 소개된다.

또한 스킬 설명에도 예산이 있다는 점을 강조한다. 커스텀 스킬이 많아질수록 description이 잘려 실제 트리거 성능이 떨어질 수 있으므로, 스킬 개수보다 짧고 정확한 설명 압축이 중요하다는 것이다.

서브에이전트 사용에서도 같은 논리가 이어진다. 포크 작업의 중간 로그를 메인 세션으로 계속 끌어오면 작업 분리의 이점이 사라지고 컨텍스트가 오염된다. 따라서 최종 산출물만 회수하고 중간 노이즈는 격리하는 편이 품질과 비용 모두에 유리하다.

## 관련 페이지

- [[concepts/agent-runtime]] - 반복 턴을 가진 런타임에서 컨텍스트 비용이 누적된다.
- [[concepts/prompt-constraints]] - 스킬 설명과 규칙 길이도 예산 관리 대상이다.
- [[concepts/harness-design]] - 작업 순서, 도구 배치, 경계를 설계하는 상위 개념이다.
- [[concepts/agent-orchestration]] - 여러 에이전트를 나눌 때 경계와 결과 회수 방식이 중요해진다.
- [[sources/2026-04-07-claude-code-leak-7-prompt-principles]] - 턴 예산, 스킬 예산, 컨텍스트 오염 방지 원칙을 설명한 원본 소스다.

## 출처

- `raw/2026-04-07-claude-code-leak-7-prompt-principles.md` - 읽기/쓰기 턴 분리, 스킬 description 예산, 포크 로그 재주입 금지 같은 컨텍스트 관리 원칙을 설명한다.
