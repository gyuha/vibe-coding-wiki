---
title: RAG
type: concept
tags: [rag, retrieval, memory]
sources: [2026-04-06-karpathy-llm-wiki.md, 2026-04-04-claude-code-lightrag.md, 2026-04-04-claude-code-cli-tools-10-picks.md, 2026-04-02-claude-code-notebooklm-infinite-memory.md, 2026-03-05-claude-code-notebooklm-mcp-research-pipeline.md]
updated: 2026-04-07
---

# RAG

RAG는 모델이 한 번의 컨텍스트 창으로 다루기 어려운 문서 코퍼스를 검색·회수해 활용하도록 만드는 구조다.

## 내용

이 위키에서는 RAG가 LightRAG 같은 그래프 기반 접근과 NotebookLM 같은 연구 보조 도구, 그리고 LLM Wiki 같은 영속적 마크다운 지식층과 비교되며 논의된다.
즉 RAG는 단독 기술이 아니라 [[concepts/context-engineering]], [[entities/notebooklm]], [[concepts/llm-wiki]]와 함께 판단해야 하는 기억 전략으로 다뤄진다.

현재 위키에서는 5개 소스가 이 주제를 다룬다. 대표적으로 Karpathy의 LLM Wiki: RAG 대신 누적되는 영속적 위키라는 발상, Claude Code + LightRAG: 대규모 문서 코퍼스를 AI로 정복하는 법, Claude Code를 더 강하게 만드는 CLI 도구 10선: MCP보다 CLI가 잘 맞는 순간들 등이 있다.

## 관련 페이지

- [[concepts/context-engineering]] - 무엇을 얼마나 어떤 형식으로 보여 줄지 설계하는 작업이다.
- [[entities/notebooklm]] - 장기 기억과 리서치 자동화 문맥의 외부 연구 도구다.
- [[concepts/llm-wiki]] - 영속적 마크다운 지식층으로 기억을 누적하는 패턴이다.
- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/automation-workflows]] - 수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.

## 등장 소스

- [[sources/2026-04-06-karpathy-llm-wiki]] - Andrej Karpathy의 LLM Wiki gist와 GeekNews 요약을 바탕으로, raw source와 wiki 사이에 영속적 markdown 지식층을 두는 발상을 RAG와 비교해 정리합니다.
- [[sources/2026-04-04-claude-code-lightrag]] - LLM의 컨텍스트 창이 아무리 커져도 수천 페이지의 문서를 다뤄야 할 때는 RAG가 필요하다. Graph RAG 기반의 오픈소스 LightRAG를 Claude Code와 연동하는 방법과, 언제 RAG를 도입해야 하는지 기준을 정리한다.
- [[sources/2026-04-04-claude-code-cli-tools-10-picks]] - Chase AI의 영상을 바탕으로, Claude Code에서 생산성을 높여 주는 10가지 CLI 도구를 역할별로 정리합니다. 연구, 배포, 백엔드, 브라우저 자동화, 로컬 모델 선택, Google Workspace 통합까지 왜 CLI가 MCP보다 더 직접적인 선택이 될 수 있는지도 함께 살펴봅니다.
- [[sources/2026-04-02-claude-code-notebooklm-infinite-memory]] - Jack Roberts의 영상을 바탕으로, Claude Code와 NotebookLM을 연결해 세션 요약을 장기 기억처럼 재사용하고 토큰 비용을 줄이는 워크플로우를 정리합니다. unofficial skill 연결, enrichment, asset generation, wrap-up memory 저장 전략까지 단계별로 살펴봅니다.
- [[sources/2026-03-05-claude-code-notebooklm-mcp-research-pipeline]] - qjc.ai의 Threads 연속 포스트를 바탕으로, Claude Code와 NotebookLM을 MCP로 연결해 리서치-분석-콘텐츠 생성을 한 줄 명령으로 자동화하는 구조를 정리합니다.

## 출처

- `raw/2026-04-06-karpathy-llm-wiki.md` - Karpathy의 LLM Wiki: RAG 대신 누적되는 영속적 위키라는 발상
- `raw/2026-04-04-claude-code-lightrag.md` - Claude Code + LightRAG: 대규모 문서 코퍼스를 AI로 정복하는 법
- `raw/2026-04-04-claude-code-cli-tools-10-picks.md` - Claude Code를 더 강하게 만드는 CLI 도구 10선: MCP보다 CLI가 잘 맞는 순간들
- `raw/2026-04-02-claude-code-notebooklm-infinite-memory.md` - Claude Code + NotebookLM으로 무한 메모리 만들기: 세션 기억, 비용, RAG를 한 번에 묶는 방법
- `raw/2026-03-05-claude-code-notebooklm-mcp-research-pipeline.md` - Claude Code에서 /research 한 번으로 끝내기: NotebookLM MCP 리서치 파이프라인 정리
