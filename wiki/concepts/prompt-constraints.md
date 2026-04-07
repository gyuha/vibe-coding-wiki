---
title: Prompt Constraints
type: concept
tags: [prompt-engineering, constraints, rules, repetition]
sources: [2026-04-07-claude-code-leak-7-prompt-principles.md]
updated: 2026-04-07
---

# Prompt Constraints

Prompt constraints는 에이전트가 할 일뿐 아니라 하지 말아야 할 일과 우선 경로까지 명시해 행동 범위를 좁히는 설계다.

## 내용

이 소스는 좋은 프롬프트를 예쁜 문장보다 운영 규칙에 가깝게 다룬다. 대표 예시는 DO & DON'T를 함께 쓰는 방식이다. 선호 도구를 제시할 때 금지 도구도 같이 적고, 문서화할 내용뿐 아니라 문서화하지 말아야 할 범위도 함께 적어 우회 행동을 막는다.

또 다른 핵심은 정말 중요한 규칙을 반복 배치하는 것이다. 안전 규칙이나 금지 규칙을 프롬프트 맨 앞, 관련 섹션, 마지막 리마인더에 다시 배치하면 최근 편향 때문에 준수율이 올라간다고 본다.

결국 이 개념은 모델이 해석으로 빠져나갈 틈을 줄이는 데 목적이 있다. 권장 경로만 주는 것보다 금지 경로를 미리 닫고, 잊으면 안 되는 규칙은 여러 위치에서 다시 상기시키는 편이 더 안정적이라는 관점이다.

## 관련 페이지

- [[concepts/agent-runtime]] - 이런 제약은 도구 호출 루프를 가진 에이전트 런타임에서 특히 중요하다.
- [[concepts/verification-gate]] - 행동 제약 중에서도 완료 주장과 관련된 핵심 제약이다.
- [[concepts/context-budgeting]] - 프롬프트 길이와 스킬 설명 길이도 제약 설계의 일부가 된다.
- [[concepts/harness-design]] - 제약 규칙을 실제 작업 하네스에 녹여 넣는 상위 개념이다.
- [[sources/2026-04-07-claude-code-leak-7-prompt-principles]] - DO & DON'T와 3중 반복 패턴을 설명한 원본 소스다.

## 출처

- `raw/2026-04-07-claude-code-leak-7-prompt-principles.md` - 해야 할 일과 하지 말아야 할 일을 함께 쓰고, 중요한 규칙을 세 번 반복하는 원칙을 설명한다.
