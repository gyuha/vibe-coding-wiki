---
title: Statusline
type: concept
tags: [statusline, context, telemetry]
sources: [2026-03-05-claude-hud-statusline-plugin.md, 2026-03-05-claude-code-statusline.md]
updated: 2026-04-07
---

# Statusline

Statusline은 세션 상태, 컨텍스트 사용량, 현재 모드 같은 운영 신호를 실시간으로 보여 주는 보조 인터페이스다.

## 내용

이 위키의 statusline 관련 문서는 이를 단순 꾸밈 요소가 아니라 운영 계기판으로 다룬다. 컨텍스트 고갈을 조기에 인지하고, 세션 복구와 handoff를 더 안정적으로 만들기 때문이다.
따라서 statusline은 [[concepts/context-engineering]], [[concepts/context-budgeting]], [[concepts/hooks]]와 함께 읽을 때 가치가 커진다.

현재 위키에서는 2개 소스가 이 주제를 다룬다. 대표적으로 Claude HUD: Claude Code를 위한 실시간 상태 표시줄(Statusline) 플러그인, Claude Code Statusline 기능으로 컨텍스트 관리하기 등이 있다.

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/context-engineering]] - 무엇을 얼마나 어떤 형식으로 보여 줄지 설계하는 작업이다.
- [[concepts/context-budgeting]] - 턴 비용, 스킬 설명 길이, 로그 오염 같은 예산 문제를 다룬다.
- [[concepts/hooks]] - 실행 시점 검증과 가드레일을 자동화하는 장치다.
- [[concepts/automation-workflows]] - 수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.

## 등장 소스

- [[sources/2026-03-05-claude-hud-statusline-plugin]] - Claude HUD는 Claude Code 환경에서 실행되는 실시간 상태 표시줄 플러그인입니다. 터미널 하단에 컨텍스트 사용량, 활성 도구, 실행 중인 에이전트, 할 일 진행도를 시각화하여 AI 세션의 투명성을 제공합니다.
- [[sources/2026-03-05-claude-code-statusline]] - Claude Code 초보자 99%가 모르는 statusline 기능으로 대화 컨텍스트 사용량을 실시간으로 확인하는 방법

## 출처

- `raw/2026-03-05-claude-hud-statusline-plugin.md` - Claude HUD: Claude Code를 위한 실시간 상태 표시줄(Statusline) 플러그인
- `raw/2026-03-05-claude-code-statusline.md` - Claude Code Statusline 기능으로 컨텍스트 관리하기
