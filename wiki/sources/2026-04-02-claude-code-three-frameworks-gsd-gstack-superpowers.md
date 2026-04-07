---
title: Claude Code 정확도를 높이는 세 가지 프레임워크: GSD, GStack, Superpowers를 어떻게 함께 볼까
type: source
tags: [claude-code, workflow, agents]
sources: [2026-04-02-claude-code-three-frameworks-gsd-gstack-superpowers.md]
updated: 2026-04-07
---

# Claude Code 정확도를 높이는 세 가지 프레임워크: GSD, GStack, Superpowers를 어떻게 함께 볼까

Eric Tech의 영상을 바탕으로, Claude Code 정확도를 높이기 위해 커뮤니티가 만든 세 가지 프레임워크 GSD, GStack, Superpowers를 비교합니다. 각각이 프로세스, 컨텍스트, 관점 중 무엇을 제약하는지와 함께 조합해서 쓰는 방법까지 정리합니다.

## 내용

Eric Tech의 영상을 바탕으로, Claude Code 정확도를 높이기 위해 커뮤니티가 만든 세 가지 프레임워크 GSD, GStack, Superpowers를 비교합니다. 각각이 프로세스, 컨텍스트, 관점 중 무엇을 제약하는지와 함께 조합해서 쓰는 방법까지 정리합니다.

이 소스는 특정 도구나 개념을 실무 관점에서 요약한 문서다.
핵심 주제는 claude-code, workflow, agents 등이다.
주요 섹션은 1) 출발점은 "Claude가 코드를 만들 수 있느냐" 가 아니라 "믿을 수 있느냐" 다, 2) Superpowers는 프로세스를 제약한다: 계획, 테스트, 리팩터링 순서를 강제한다, 3) GSD는 컨텍스트를 제약한다: 세션을 50% 아래로 유지해 정확도를 지키려 한다, 4) GStack은 관점을 제약한다: 하나의 범용 에이전트 대신 specialist role을 쓴다 등으로 구성되어 있다.
이 영상의 좋은 점은 `GSD`, `GStack`, `Superpowers` 를 단순히 "요즘 뜨는 Claude Code 프레임워크" 로 묶지 않는다는 데 있습니다. 발표자는 세 프레임워크가 같은 문제를 푸는 경쟁 관계가 아니라, **서로 다른 병목을 해결하려는 설계** 라고 설명합니다. 즉 어떤 것이 최고인가를 고르는 이야기라기보다, Claude Code의 정확도와 일관성을 떨어뜨리는 원인이 무엇이고 그 원인마다 어떤 프레임워크가 잘 맞는지를 구분해 보는 이야기입니다 (근거: [t=7](https://youtu.be/bzutStZJ1Ig?t=7), [t=113](https://youtu.be/bzutStZJ1Ig?t=113), [t=605](https://youtu.be/bzutStZJ1Ig?t=605)).

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[concepts/agent-orchestration]] - 여러 역할과 단계를 분리해 조율하는 구조를 다루는 개념이다.
- [[concepts/automation-workflows]] - 수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.
- [[concepts/claude-code-frameworks]] - Claude Code 위 운영 레이어들을 비교하는 개념이다.
- [[entities/superpowers]] - 스킬 기반 운영 레이어를 대표하는 프레임워크다.

## 출처

- `raw/2026-04-02-claude-code-three-frameworks-gsd-gstack-superpowers.md` - Eric Tech의 영상을 바탕으로, Claude Code 정확도를 높이기 위해 커뮤니티가 만든 세 가지 프레임워크 GSD, GStack, Superpowers를 비교합니다. 각각이 프로세스, 컨텍스트, 관점 중 무엇을 제약하는지와 함께 조합해서 쓰는 방법까지 정리합니다.
