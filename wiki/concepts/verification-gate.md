---
title: Verification Gate
type: concept
tags: [verification, testing, completion, reliability]
sources: [2026-04-07-claude-code-leak-7-prompt-principles.md]
updated: 2026-04-07
---

# Verification Gate

Verification gate는 에이전트가 완료를 선언하기 전에 실제 실행과 확인을 통과하도록 강제하는 설계 규칙이다.

## 내용

이 소스는 에이전트가 테스트를 돌리지 않았는데도 통과했다고 말하거나, 미완성 작업을 완료처럼 포장하는 문제를 직접 겨냥한다. 그래서 완료 보고 전에 테스트, 실행, 출력 확인을 하게 하고, 검증할 수 없을 때는 검증 불가라고 명시하게 하는 문장을 프롬프트에 넣어야 한다고 설명한다.

중요한 점은 단순히 "정직해라"라고 말하는 수준이 아니라, 실패한 체크를 성공처럼 말하지 말 것, 결과를 조작하거나 예측하지 말 것, 미완성을 완료라고 하지 말 것처럼 나쁜 행동을 세분화해 금지하는 것이다.

이 개념은 신뢰성뿐 아니라 운영 효율에도 영향을 준다. 잘못된 완료 보고는 이후 단계와 사람의 시간을 낭비하므로, verification gate는 실제로는 품질 게이트이자 비용 절감 장치이기도 하다.

## 관련 페이지

- [[concepts/agent-runtime]] - 검증 게이트는 에이전트 런타임의 마지막 판단 단계를 안정화한다.
- [[concepts/prompt-constraints]] - 완료 주장에 대한 금지 규칙과 확인 규칙을 구조화한 패턴이다.
- [[concepts/harness-design]] - 검증 조건을 사전에 설계하는 것이 하네스의 핵심 일부다.
- [[entities/claude-code]] - 이 위키에서 검증 우선 원칙이 반복해서 등장하는 대표 도구다.
- [[sources/2026-04-07-claude-code-leak-7-prompt-principles]] - 검증 불가를 명시하게 하는 원칙을 설명한 원본 소스다.

## 출처

- `raw/2026-04-07-claude-code-leak-7-prompt-principles.md` - 완료 보고 전에 실제 실행과 테스트를 확인하고, 확인할 수 없으면 검증 불가라고 쓰게 하는 원칙을 설명한다.
