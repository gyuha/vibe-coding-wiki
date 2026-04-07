---
title: Hooks
type: concept
tags: [hooks, automation, guardrails]
sources: [2026-04-01-claude-howto-complete-guide.md, 2026-04-01-claude-code-source-code-9-secrets.md, 2026-03-05-claude-code-hooks.md, 2026-03-02-claude-forge-5-minute-setup-workflow.md, 2026-02-18-claude-code-100x-usage-guide.md]
updated: 2026-04-07
---

# Hooks

Hooks는 특정 시점에 검증, 차단, 보조 작업을 자동 실행해 에이전트의 행동을 감시하고 보정하는 장치다.

## 내용

이 위키의 hook 관련 문서는 보안 자동화, 커밋 전 검사, 상태 동기화, 세션 규율 같은 사용 사례를 다룬다. 단순 편의 기능이 아니라 팀 규칙을 실행 시점에 강제하는 운영 계층에 가깝다.
Hooks는 [[concepts/verification-gate]]와 직접 연결되고, 보통 [[entities/claude-code]], [[concepts/harness-design]], [[concepts/automation-workflows]] 안에서 함께 작동한다.

현재 위키에서는 5개 소스가 이 주제를 다룬다. 대표적으로 주말 만에 Claude Code 마스터하기: claude-howto 완전 분석, 유출된 Claude Code 소스코드 51만 줄에서 발견한 9가지 비밀, Claude Code Hooks 완전 정복: 이벤트/결정 제어/비동기까지 한 번에 이해하기 등이 있다.

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/verification-gate]] - 완료 선언 전에 실행과 확인을 강제하는 품질 게이트다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[concepts/automation-workflows]] - 수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.
- [[concepts/prompt-constraints]] - 행동 범위를 좁히는 프롬프트 설계 원칙과 연결된다.

## 등장 소스

- [[sources/2026-04-01-claude-howto-complete-guide]] - GitHub 스타 5,900개를 돌파한 claude-howto 리포지토리를 분석합니다. 슬래시 커맨드부터 서브에이전트, MCP, 훅, 플러그인까지 10개 모듈로 구성된 체계적인 Claude Code 학습 경로를 소개합니다.
- [[sources/2026-04-01-claude-code-source-code-9-secrets]] - 누군가 유출된 Claude Code 소스코드 51만 줄을 뜯어봤습니다. 대부분의 사람이 모르고 지나치는 9가지를 정리했어요. 페라리를 1단 기어로만 몰고 있었다면, 이제 기어를 올릴 때입니다.
- [[sources/2026-03-05-claude-code-hooks]] - Claude Code Hooks의 이벤트 라이프사이클, 설정 스키마, matcher, 종료 코드와 JSON 결정 제어, prompt/agent/HTTP/async 훅의 제약과 실전 패턴을 공식 문서 근거로 정리합니다.
- [[sources/2026-03-02-claude-forge-5-minute-setup-workflow]] - 영상 내용을 바탕으로 Claude Forge의 핵심 개념(설정 3축), 설치/검증 절차, 워크플로 파이프라인, 보안 자동화 포인트를 타임스탬프 근거와 함께 정리합니다.
- [[sources/2026-02-18-claude-code-100x-usage-guide]] - 메이커 에반 영상(클로드 이렇게 쓰면 100배 차이 납니다)을 바탕으로, Claude Code를 시스템처럼 운용하기 위한 설정/기억/훅/프로젝트 구조 원칙을 실무 관점에서 정리했습니다.

## 출처

- `raw/2026-04-01-claude-howto-complete-guide.md` - 주말 만에 Claude Code 마스터하기: claude-howto 완전 분석
- `raw/2026-04-01-claude-code-source-code-9-secrets.md` - 유출된 Claude Code 소스코드 51만 줄에서 발견한 9가지 비밀
- `raw/2026-03-05-claude-code-hooks.md` - Claude Code Hooks 완전 정복: 이벤트/결정 제어/비동기까지 한 번에 이해하기
- `raw/2026-03-02-claude-forge-5-minute-setup-workflow.md` - Claude Forge 5분 세팅 가이드: CLAUDE.md, 에이전트, 훅으로 Claude Code를 운영 환경으로 바꾸는 방법
- `raw/2026-02-18-claude-code-100x-usage-guide.md` - 클로드 코드, 이렇게 쓰면 생산성이 벌어진다: 30일 실전에서 뽑은 핵심 원칙
