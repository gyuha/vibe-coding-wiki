---
title: GStack
type: entity
tags: [framework, agents, runtime]
sources: [2026-04-02-gstack-vs-harness-engineering-practical-view.md, 2026-03-24-gstack-why-it-spread-fast.md, 2026-03-23-gstack-claude-code-skills.md]
updated: 2026-04-07
---

# GStack

GStack은 Claude Code를 팀처럼 움직이게 만드는 다중 에이전트 프레임워크로 자주 비교 대상에 오른다.

## 내용

GStack 관련 문서는 역할 분리, browse/runtime 분리, 컨텍스트 관리, 자기 평가 한계 같은 문제를 해결하려는 설계로 이를 설명한다. 이름 자체보다 어떤 문제를 풀도록 설계됐는지가 더 중요하다는 시각이 반복된다.
이 엔티티는 [[concepts/agent-orchestration]], [[concepts/context-budgeting]], [[concepts/claude-code-frameworks]], [[concepts/harness-design]]과 긴밀히 연결된다.

현재 위키에서는 3개 소스가 이 주제를 다룬다. 대표적으로 GStack과 Harness Engineering, 진짜 중요한 건 이름이 아니라 문제 설정이다, 왜 gstack는 이렇게 빨리 퍼졌나: Claude Code를 팀처럼 움직이게 만드는 설계, gstack 분석: Garry Tan의 Claude Code Skills는 어떻게 AI를 가상 엔지니어링 팀으로 바꾸는가 등이 있다.

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/agent-orchestration]] - 여러 역할과 단계를 분리해 조율하는 구조를 다루는 개념이다.
- [[concepts/context-budgeting]] - 턴 비용, 스킬 설명 길이, 로그 오염 같은 예산 문제를 다룬다.
- [[concepts/claude-code-frameworks]] - Claude Code 위 운영 레이어들을 비교하는 개념이다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.

## 등장 소스

- [[sources/2026-04-02-gstack-vs-harness-engineering-practical-view]] - Jay Choi의 영상을 바탕으로, GStack과 Harness Engineering을 유행하는 AI 코딩 용어가 아니라 실제 문제를 푸는 설계 방식으로 해석합니다. 역할 분리, 컨텍스트 관리, 자기 평가 한계, 프로젝트 규칙 전달 문제를 어떻게 다루는지 정리합니다.
- [[sources/2026-03-24-gstack-why-it-spread-fast]] - 2026-03-19에 올라온 오늘코드 영상을 바탕으로, gstack가 왜 빠르게 주목받았는지와 browse/runtime 설계가 어떤 trade-off 위에서 만들어졌는지 정리합니다.
- [[sources/2026-03-23-gstack-claude-code-skills]] - 오늘코드 영상과 garrytan/gstack 공식 문서를 바탕으로, gstack의 역할 기반 워크플로, browse 아키텍처, accessibility ref 시스템, 그리고 실전 적용 포인트를 정리합니다.

## 출처

- `raw/2026-04-02-gstack-vs-harness-engineering-practical-view.md` - GStack과 Harness Engineering, 진짜 중요한 건 이름이 아니라 문제 설정이다
- `raw/2026-03-24-gstack-why-it-spread-fast.md` - 왜 gstack는 이렇게 빨리 퍼졌나: Claude Code를 팀처럼 움직이게 만드는 설계
- `raw/2026-03-23-gstack-claude-code-skills.md` - gstack 분석: Garry Tan의 Claude Code Skills는 어떻게 AI를 가상 엔지니어링 팀으로 바꾸는가
