---
title: Context Engineering
type: concept
tags: [context, engineering, memory]
sources: [2026-04-07-claude-code-leak-7-prompt-principles.md, 2026-04-04-claude-code-cli-tools-10-picks.md, 2026-04-02-claude-code-notebooklm-infinite-memory.md, 2026-03-13-get-shit-done-spec-driven-development-system.md, 2026-03-05-claude-hud-statusline-plugin.md, 2026-03-05-claude-code-statusline.md, 2026-03-05-claude-code-notebooklm-mcp-research-pipeline.md, 2026-03-04-mcp-9-practical-guide-2026.md]
updated: 2026-04-07
---

# Context Engineering

Context engineering은 모델에게 무엇을 어떤 순서와 형식으로 보여 줄지 설계해 품질과 비용을 함께 관리하는 작업이다.

## 내용

이 위키의 context engineering 관련 문서는 파일 읽기 순서, 세션 요약, 장기 기억 연결, statusline, memory 축약, 외부 도구 연결까지 폭넓은 층위를 포함한다. 컨텍스트 관리가 곧 비용 관리이자 품질 관리라는 시각이 핵심이다.
이 개념은 [[concepts/context-budgeting]], [[concepts/mcp]], [[concepts/llm-wiki]], [[entities/notebooklm]]과 특히 강하게 맞닿아 있다.

현재 위키에서는 8개 소스가 이 주제를 다룬다. 대표적으로 유출된 Claude Code 소스에서 읽은 7가지 프롬프트 원칙, Claude Code를 더 강하게 만드는 CLI 도구 10선: MCP보다 CLI가 잘 맞는 순간들, Claude Code + NotebookLM으로 무한 메모리 만들기: 세션 기억, 비용, RAG를 한 번에 묶는 방법 등이 있다.

## 관련 페이지

- [[concepts/context-budgeting]] - 턴 비용, 스킬 설명 길이, 로그 오염 같은 예산 문제를 다룬다.
- [[concepts/mcp]] - 외부 시스템을 모델과 연결하는 표준 프로토콜이다.
- [[concepts/llm-wiki]] - 영속적 마크다운 지식층으로 기억을 누적하는 패턴이다.
- [[entities/notebooklm]] - 장기 기억과 리서치 자동화 문맥의 외부 연구 도구다.
- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.

## 등장 소스

- [[sources/2026-04-07-claude-code-leak-7-prompt-principles]] - 샘 호트만의 영상을 바탕으로, 유출된 Claude Code 소스를 기술 복제 관점이 아니라 Anthropic이 AI에게 어떻게 지시했는지를 보여주는 7가지 프롬프트·컨텍스트 설계 원칙으로 정리합니다.
- [[sources/2026-04-04-claude-code-cli-tools-10-picks]] - Chase AI의 영상을 바탕으로, Claude Code에서 생산성을 높여 주는 10가지 CLI 도구를 역할별로 정리합니다. 연구, 배포, 백엔드, 브라우저 자동화, 로컬 모델 선택, Google Workspace 통합까지 왜 CLI가 MCP보다 더 직접적인 선택이 될 수 있는지도 함께 살펴봅니다.
- [[sources/2026-04-02-claude-code-notebooklm-infinite-memory]] - Jack Roberts의 영상을 바탕으로, Claude Code와 NotebookLM을 연결해 세션 요약을 장기 기억처럼 재사용하고 토큰 비용을 줄이는 워크플로우를 정리합니다. unofficial skill 연결, enrichment, asset generation, wrap-up memory 저장 전략까지 단계별로 살펴봅니다.
- [[sources/2026-03-13-get-shit-done-spec-driven-development-system]] - Claude Code, OpenCode, Gemini CLI, Codex를 위한 가볍고 강력한 메타 프롬프팅 및 컨텍스트 엔지니어링 시스템인 GSD를 소개합니다.
- [[sources/2026-03-05-claude-hud-statusline-plugin]] - Claude HUD는 Claude Code 환경에서 실행되는 실시간 상태 표시줄 플러그인입니다. 터미널 하단에 컨텍스트 사용량, 활성 도구, 실행 중인 에이전트, 할 일 진행도를 시각화하여 AI 세션의 투명성을 제공합니다.
- [[sources/2026-03-05-claude-code-statusline]] - Claude Code 초보자 99%가 모르는 statusline 기능으로 대화 컨텍스트 사용량을 실시간으로 확인하는 방법
- [[sources/2026-03-05-claude-code-notebooklm-mcp-research-pipeline]] - qjc.ai의 Threads 연속 포스트를 바탕으로, Claude Code와 NotebookLM을 MCP로 연결해 리서치-분석-콘텐츠 생성을 한 줄 명령으로 자동화하는 구조를 정리합니다.
- [[sources/2026-03-04-mcp-9-practical-guide-2026]] - 전 스타트업 CTO가 실무에서 10개월간 사용한 MCP 9개를 필수/선택/주의로 분류하고, 각각의 장단점과 대안을 타임스탬프 근거와 함께 정리합니다.

## 출처

- `raw/2026-04-07-claude-code-leak-7-prompt-principles.md` - 유출된 Claude Code 소스에서 읽은 7가지 프롬프트 원칙
- `raw/2026-04-04-claude-code-cli-tools-10-picks.md` - Claude Code를 더 강하게 만드는 CLI 도구 10선: MCP보다 CLI가 잘 맞는 순간들
- `raw/2026-04-02-claude-code-notebooklm-infinite-memory.md` - Claude Code + NotebookLM으로 무한 메모리 만들기: 세션 기억, 비용, RAG를 한 번에 묶는 방법
- `raw/2026-03-13-get-shit-done-spec-driven-development-system.md` - GSD - AI 코드 개발을 위한 컨텍스트 엔지니어링 및 스펙 기반 개발 시스템
- `raw/2026-03-05-claude-hud-statusline-plugin.md` - Claude HUD: Claude Code를 위한 실시간 상태 표시줄(Statusline) 플러그인
- `raw/2026-03-05-claude-code-statusline.md` - Claude Code Statusline 기능으로 컨텍스트 관리하기
- `raw/2026-03-05-claude-code-notebooklm-mcp-research-pipeline.md` - Claude Code에서 /research 한 번으로 끝내기: NotebookLM MCP 리서치 파이프라인 정리
- `raw/2026-03-04-mcp-9-practical-guide-2026.md` - 실무에서 10개월 써본 MCP 9개 정리: 2026년 필수 vs 대체 가능 vs 주의 필요
