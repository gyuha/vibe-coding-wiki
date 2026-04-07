---
title: Superpowers
type: entity
tags: [framework, skills, workflow]
sources: [2026-04-02-claude-code-three-frameworks-gsd-gstack-superpowers.md, 2026-03-16-superpowers-skills-persuasion-science.md, 2026-03-16-claude-code-superpowers-guide.md, 2026-03-15-claude-code-frameworks-gsd-omc-superpowers.md, 2026-03-15-claude-code-frameworks-10-guide.md]
updated: 2026-04-07
---

# Superpowers

Superpowers는 Claude Code 위에 스킬과 워크플로우 레이어를 얹는 대표적인 커뮤니티 프레임워크다.

## 내용

이 위키에서 Superpowers는 단순 플러그인보다 작업 절차를 표준화하는 운영 레이어로 읽힌다. 브레인스토밍, 계획, TDD, 코드 리뷰, 시각 보조 같은 스킬 묶음이 핵심이다.
Superpowers 관련 문서는 스킬 description 설계, 세션 부트스트랩, 프레임워크 비교, 플러그인 구조를 함께 다룬다. 따라서 [[concepts/skills]], [[concepts/claude-code-frameworks]], [[concepts/harness-design]]과 함께 보는 편이 좋다.

현재 위키에서는 5개 소스가 이 주제를 다룬다. 대표적으로 Claude Code 정확도를 높이는 세 가지 프레임워크: GSD, GStack, Superpowers를 어떻게 함께 볼까, Superpowers: 스킬(Skills)이라는 추상화와 설득의 과학, Claude Code Superpowers 가이드: 질문, 계획, TDD, 서브에이전트를 자동 흐름으로 묶는 법 등이 있다.

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/skills]] - 반복 작업을 재사용 가능한 운영 규칙으로 묶는 단위다.
- [[concepts/claude-code-frameworks]] - Claude Code 위 운영 레이어들을 비교하는 개념이다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[concepts/prompt-constraints]] - 행동 범위를 좁히는 프롬프트 설계 원칙과 연결된다.

## 등장 소스

- [[sources/2026-04-02-claude-code-three-frameworks-gsd-gstack-superpowers]] - Eric Tech의 영상을 바탕으로, Claude Code 정확도를 높이기 위해 커뮤니티가 만든 세 가지 프레임워크 GSD, GStack, Superpowers를 비교합니다. 각각이 프로세스, 컨텍스트, 관점 중 무엇을 제약하는지와 함께 조합해서 쓰는 방법까지 정리합니다.
- [[sources/2026-03-16-superpowers-skills-persuasion-science]] - Jesse Vincent의 Superpowers 프레임워크를 통해 살펴보는 에이전트 스킬(Skills)의 본질, 세션 부트스트랩, 그리고 설득 원칙을 활용한 에이전트 제어 전략.
- [[sources/2026-03-16-claude-code-superpowers-guide]] - 하리아빠 영상 내용을 바탕으로 obra/superpowers가 왜 질문-계획-TDD-서브에이전트-리뷰 흐름을 강제하는지, 실제 데모와 운영 팁까지 정리합니다.
- [[sources/2026-03-15-claude-code-frameworks-gsd-omc-superpowers]] - GSD, oh-my-claudecode, Superpowers를 같은 선에서 비교하면 자주 헷갈립니다. 세 도구의 철학, 아키텍처, 강점, 약점, 그리고 PM-Skills와의 궁합까지 한 번에 정리합니다.
- [[sources/2026-03-15-claude-code-frameworks-10-guide]] - GSD, oh-my-claudecode, Superpowers와 비슷한 Claude Code 개발 프레임워크 10가지를 프로젝트 분해, 오케스트레이션, 특화 스킬 관점에서 정리합니다.

## 출처

- `raw/2026-04-02-claude-code-three-frameworks-gsd-gstack-superpowers.md` - Claude Code 정확도를 높이는 세 가지 프레임워크: GSD, GStack, Superpowers를 어떻게 함께 볼까
- `raw/2026-03-16-superpowers-skills-persuasion-science.md` - Superpowers: 스킬(Skills)이라는 추상화와 설득의 과학
- `raw/2026-03-16-claude-code-superpowers-guide.md` - Claude Code Superpowers 가이드: 질문, 계획, TDD, 서브에이전트를 자동 흐름으로 묶는 법
- `raw/2026-03-15-claude-code-frameworks-gsd-omc-superpowers.md` - Claude Code 프레임워크 비교: GSD, oh-my-claudecode, Superpowers 중 무엇을 써야 할까
- `raw/2026-03-15-claude-code-frameworks-10-guide.md` - Claude Code 개발 프레임워크 10선: GSD, oh-my-claudecode, Superpowers와 비슷한 시스템 총정리
