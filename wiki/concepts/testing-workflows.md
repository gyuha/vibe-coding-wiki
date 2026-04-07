---
title: Testing Workflows
type: concept
tags: [testing, verification, quality]
sources: [2026-04-05-superpowers-plugin-claude-code-guide.md, 2026-03-16-superpowers-skills-persuasion-science.md, 2026-03-16-claude-code-superpowers-guide.md, 2026-03-13-get-shit-done-spec-driven-development-system.md, 2026-03-04-15-year-cto-vibe-coding.md, 2026-03-02-claude-forge-5-minute-setup-workflow.md, 2026-02-21-anthropic-skills-complete-guide.md]
updated: 2026-04-07
---

# Testing Workflows

Testing workflows는 AI가 만든 결과를 코드 실행, 테스트, 리뷰 절차로 다시 고정해 품질 저점을 끌어올리는 운영 방식이다.

## 내용

이 위키의 테스트 관련 소스는 TDD, go-loop, 리뷰, handoff 검증, 완료 보고 전 실행 확인을 반복해서 강조한다. 빠른 생성보다 검증 루프가 더 중요하다는 관점이다.
그래서 testing workflows는 [[concepts/verification-gate]], [[concepts/vibe-coding]], [[concepts/ai-productivity]]와 긴밀히 연결된다.

현재 위키에서는 7개 소스가 이 주제를 다룬다. 대표적으로 Claude Code Superpowers 플러그인 완전 정복 가이드, Superpowers: 스킬(Skills)이라는 추상화와 설득의 과학, Claude Code Superpowers 가이드: 질문, 계획, TDD, 서브에이전트를 자동 흐름으로 묶는 법 등이 있다.

## 관련 페이지

- [[concepts/verification-gate]] - 완료 선언 전에 실행과 확인을 강제하는 품질 게이트다.
- [[concepts/vibe-coding]] - 속도와 통제력 사이의 균형을 다루는 작업 방식이다.
- [[concepts/ai-productivity]] - 속도뿐 아니라 품질과 인지 비용까지 포함한 생산성 관점이다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.

## 등장 소스

- [[sources/2026-04-05-superpowers-plugin-claude-code-guide]] - Claude Code의 Superpowers 플러그인을 깊이 파헤칩니다. 브레인스토밍부터 TDD, 코드 리뷰, 비주얼 컴패니언까지 14개 스킬과 7단계 워크플로우를 완전히 이해하고 실무에 적용하는 방법을 안내합니다.
- [[sources/2026-03-16-superpowers-skills-persuasion-science]] - Jesse Vincent의 Superpowers 프레임워크를 통해 살펴보는 에이전트 스킬(Skills)의 본질, 세션 부트스트랩, 그리고 설득 원칙을 활용한 에이전트 제어 전략.
- [[sources/2026-03-16-claude-code-superpowers-guide]] - 하리아빠 영상 내용을 바탕으로 obra/superpowers가 왜 질문-계획-TDD-서브에이전트-리뷰 흐름을 강제하는지, 실제 데모와 운영 팁까지 정리합니다.
- [[sources/2026-03-13-get-shit-done-spec-driven-development-system]] - Claude Code, OpenCode, Gemini CLI, Codex를 위한 가볍고 강력한 메타 프롬프팅 및 컨텍스트 엔지니어링 시스템인 GSD를 소개합니다.
- [[sources/2026-03-04-15-year-cto-vibe-coding]] - 15년 경력 전 CTO가 바이브 코딩의 불안감을 해소하면서도 AI 시대의 생산성을 포기하지 않기 위해 만든 tdd-go-loop 워크플로우 오케스트레이터. 켄트 백의 증강형 코딩에서 영감을 받아, TDD 기반 체크리스트와 하위 에이전트 시스템으로 코드 통제력과 몰입을 동시에 확보하는 실전 방법론을 다룬다.
- [[sources/2026-03-02-claude-forge-5-minute-setup-workflow]] - 영상 내용을 바탕으로 Claude Forge의 핵심 개념(설정 3축), 설치/검증 절차, 워크플로 파이프라인, 보안 자동화 포인트를 타임스탬프 근거와 함께 정리합니다.
- [[sources/2026-02-21-anthropic-skills-complete-guide]] - The Complete Guide to Building Skills for Claude(PDF) 전 장(Introduction~Reference C)을 한국어로 재구성해, Skill 구조·MCP 연계·테스트·배포·운영 체크리스트까지 한 번에 정리합니다.

## 출처

- `raw/2026-04-05-superpowers-plugin-claude-code-guide.md` - Claude Code Superpowers 플러그인 완전 정복 가이드
- `raw/2026-03-16-superpowers-skills-persuasion-science.md` - Superpowers: 스킬(Skills)이라는 추상화와 설득의 과학
- `raw/2026-03-16-claude-code-superpowers-guide.md` - Claude Code Superpowers 가이드: 질문, 계획, TDD, 서브에이전트를 자동 흐름으로 묶는 법
- `raw/2026-03-13-get-shit-done-spec-driven-development-system.md` - GSD - AI 코드 개발을 위한 컨텍스트 엔지니어링 및 스펙 기반 개발 시스템
- `raw/2026-03-04-15-year-cto-vibe-coding.md` - 15년차 CTO가 바이브 코딩하는 방법: 증강형 코딩과 tdd-go-loop 워크플로우
- `raw/2026-03-02-claude-forge-5-minute-setup-workflow.md` - Claude Forge 5분 세팅 가이드: CLAUDE.md, 에이전트, 훅으로 Claude Code를 운영 환경으로 바꾸는 방법
- `raw/2026-02-21-anthropic-skills-complete-guide.md` - Anthropic Skill 가이드 전체 재구성: 설계, 테스트, 배포, 트러블슈팅까지
