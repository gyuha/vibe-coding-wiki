---
title: NotebookLM
type: entity
tags: [product, research, memory]
sources: [2026-04-04-claude-code-cli-tools-10-picks.md, 2026-04-02-claude-code-notebooklm-infinite-memory.md, 2026-03-05-claude-code-notebooklm-mcp-research-pipeline.md]
updated: 2026-04-07
---

# NotebookLM

NotebookLM은 Claude Code와 연결될 때 장기 메모리, 리서치 수집, RAG형 지식 재사용을 돕는 외부 연구 도구로 등장한다.

## 내용

NotebookLM 관련 소스들은 보통 세션 밖 지식을 다시 가져오는 연구 보조 계층으로 이를 해석한다. YouTube 수집, 리서치 파이프라인, 세션 기억 재사용, 비용 절감 같은 목적이 중심이다.
이 엔티티는 [[concepts/mcp]], [[concepts/rag]], [[concepts/context-budgeting]]과 함께 읽을 때 의미가 더 분명해진다. Claude Code와 직접 결합되는 사례가 많기 때문에 [[entities/claude-code]]와도 밀접하다.

현재 위키에서는 3개 소스가 이 주제를 다룬다. 대표적으로 Claude Code를 더 강하게 만드는 CLI 도구 10선: MCP보다 CLI가 잘 맞는 순간들, Claude Code + NotebookLM으로 무한 메모리 만들기: 세션 기억, 비용, RAG를 한 번에 묶는 방법, Claude Code에서 /research 한 번으로 끝내기: NotebookLM MCP 리서치 파이프라인 정리 등이 있다.

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/mcp]] - 외부 시스템을 모델과 연결하는 표준 프로토콜이다.
- [[concepts/rag]] - 대규모 문서 기억과 회수를 다루는 검색 기반 구조다.
- [[concepts/context-budgeting]] - 턴 비용, 스킬 설명 길이, 로그 오염 같은 예산 문제를 다룬다.
- [[concepts/automation-workflows]] - 수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.

## 등장 소스

- [[sources/2026-04-04-claude-code-cli-tools-10-picks]] - Chase AI의 영상을 바탕으로, Claude Code에서 생산성을 높여 주는 10가지 CLI 도구를 역할별로 정리합니다. 연구, 배포, 백엔드, 브라우저 자동화, 로컬 모델 선택, Google Workspace 통합까지 왜 CLI가 MCP보다 더 직접적인 선택이 될 수 있는지도 함께 살펴봅니다.
- [[sources/2026-04-02-claude-code-notebooklm-infinite-memory]] - Jack Roberts의 영상을 바탕으로, Claude Code와 NotebookLM을 연결해 세션 요약을 장기 기억처럼 재사용하고 토큰 비용을 줄이는 워크플로우를 정리합니다. unofficial skill 연결, enrichment, asset generation, wrap-up memory 저장 전략까지 단계별로 살펴봅니다.
- [[sources/2026-03-05-claude-code-notebooklm-mcp-research-pipeline]] - qjc.ai의 Threads 연속 포스트를 바탕으로, Claude Code와 NotebookLM을 MCP로 연결해 리서치-분석-콘텐츠 생성을 한 줄 명령으로 자동화하는 구조를 정리합니다.

## 출처

- `raw/2026-04-04-claude-code-cli-tools-10-picks.md` - Claude Code를 더 강하게 만드는 CLI 도구 10선: MCP보다 CLI가 잘 맞는 순간들
- `raw/2026-04-02-claude-code-notebooklm-infinite-memory.md` - Claude Code + NotebookLM으로 무한 메모리 만들기: 세션 기억, 비용, RAG를 한 번에 묶는 방법
- `raw/2026-03-05-claude-code-notebooklm-mcp-research-pipeline.md` - Claude Code에서 /research 한 번으로 끝내기: NotebookLM MCP 리서치 파이프라인 정리
