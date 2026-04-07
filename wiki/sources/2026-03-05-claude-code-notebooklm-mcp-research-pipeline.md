---
title: Claude Code에서 /research 한 번으로 끝내기: NotebookLM MCP 리서치 파이프라인 정리
type: source
tags: [claude-code, mcp, notebooklm]
sources: [2026-03-05-claude-code-notebooklm-mcp-research-pipeline.md]
updated: 2026-04-07
---

# Claude Code에서 /research 한 번으로 끝내기: NotebookLM MCP 리서치 파이프라인 정리

qjc.ai의 Threads 연속 포스트를 바탕으로, Claude Code와 NotebookLM을 MCP로 연결해 리서치-분석-콘텐츠 생성을 한 줄 명령으로 자동화하는 구조를 정리합니다.

## 내용

qjc.ai의 Threads 연속 포스트를 바탕으로, Claude Code와 NotebookLM을 MCP로 연결해 리서치-분석-콘텐츠 생성을 한 줄 명령으로 자동화하는 구조를 정리합니다.

이 소스는 특정 도구나 개념을 실무 관점에서 요약한 문서다.
핵심 주제는 claude-code, mcp, notebooklm 등이다.
주요 섹션은 1) 왜 이 파이프라인이 필요한가: "컨텍스트 핑퐁" 제거, 2) MCP는 무엇을 해결하나: 두 도구 사이의 전용 통로, 3) 실제 구조: `/research` 한 줄 뒤에서 벌어지는 일, 4) 프리셋이 중요한 이유: 자동화보다 '의도 고정'이 더 크다 등으로 구성되어 있다.
Claude Code에서 `/research` 를 한 번 실행하면 NotebookLM이 자료 수집과 분석을 맡고, 다시 Claude Code가 결과를 받아 글쓰기와 후속 작업까지 이어가는 흐름을 만들 수 있습니다.<br>이 글은 `qjc.ai` 의 Threads 연속 포스트(원글 + 1~7)를 기준으로, 왜 이런 연결이 필요한지와 실제 파이프라인이 어떤 식으로 작동하는지를 구조적으로 정리한 문서입니다.<br>문서 확인 시점은 **2026-03-06** 입니다.

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/mcp]] - 외부 시스템을 모델과 연결하는 표준 프로토콜이다.
- [[concepts/context-engineering]] - 무엇을 얼마나 어떤 형식으로 보여 줄지 설계하는 작업이다.
- [[concepts/rag]] - 대규모 문서 기억과 회수를 다루는 검색 기반 구조다.
- [[entities/notebooklm]] - 장기 기억과 리서치 자동화 문맥의 외부 연구 도구다.

## 출처

- `raw/2026-03-05-claude-code-notebooklm-mcp-research-pipeline.md` - qjc.ai의 Threads 연속 포스트를 바탕으로, Claude Code와 NotebookLM을 MCP로 연결해 리서치-분석-콘텐츠 생성을 한 줄 명령으로 자동화하는 구조를 정리합니다.
