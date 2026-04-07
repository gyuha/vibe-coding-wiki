---
title: Claude Code + NotebookLM으로 무한 메모리 만들기: 세션 기억, 비용, RAG를 한 번에 묶는 방법
type: source
tags: [claude-code, notebooklm, workflow]
sources: [2026-04-02-claude-code-notebooklm-infinite-memory.md]
updated: 2026-04-07
---

# Claude Code + NotebookLM으로 무한 메모리 만들기: 세션 기억, 비용, RAG를 한 번에 묶는 방법

Jack Roberts의 영상을 바탕으로, Claude Code와 NotebookLM을 연결해 세션 요약을 장기 기억처럼 재사용하고 토큰 비용을 줄이는 워크플로우를 정리합니다. unofficial skill 연결, enrichment, asset generation, wrap-up memory 저장 전략까지 단계별로 살펴봅니다.

## 내용

Jack Roberts의 영상을 바탕으로, Claude Code와 NotebookLM을 연결해 세션 요약을 장기 기억처럼 재사용하고 토큰 비용을 줄이는 워크플로우를 정리합니다. unofficial skill 연결, enrichment, asset generation, wrap-up memory 저장 전략까지 단계별로 살펴봅니다.

이 소스는 사례 기반 워크플로우 문서다.
핵심 주제는 claude-code, notebooklm, workflow 등이다.
주요 섹션은 1) 출발점은 Claude의 "세션성 기억" 한계를 NotebookLM으로 우회하는 것이다, 2) 연결 방식의 핵심은 공식 기능보다 "Skill + unofficial bridge" 에 가깝다, 3) 첫 번째 실전 패턴은 enrichment다: 프로젝트 전체를 NotebookLM에 넣고 다시 요약받는다, 4) 두 번째 패턴은 asset generation이다: Claude는 오케스트레이터, NotebookLM은 생산기 등으로 구성되어 있다.
이 영상이 흥미로운 이유는 단순히 "Claude에 NotebookLM을 붙일 수 있다" 는 데 있지 않습니다. 발표자는 Claude의 짧은 세션 기억 문제를 NotebookLM의 RAG 기반 저장소로 우회하면서, 동시에 비용을 줄이고, 리서치·에셋 생성·세션 요약까지 하나의 워크플로우로 묶을 수 있다고 주장합니다. 즉 이 영상의 핵심은 메모리 기능 하나가 아니라, **Claude는 실행과 오케스트레이션을 맡고, NotebookLM은 장기 기억과 대규모 문맥 검색을 맡는 분업 구조** 에 있습니다 (근거: [t=4](https://youtu.be/6t32nPxeJb8?t=4), [t=211](https://youtu.be/6t32nPxeJb8?t=211), [t=913](https://youtu.be/6t32nPxeJb8?t=913)).

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[concepts/automation-workflows]] - 수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.
- [[concepts/context-engineering]] - 무엇을 얼마나 어떤 형식으로 보여 줄지 설계하는 작업이다.
- [[concepts/rag]] - 대규모 문서 기억과 회수를 다루는 검색 기반 구조다.
- [[entities/notebooklm]] - 장기 기억과 리서치 자동화 문맥의 외부 연구 도구다.

## 출처

- `raw/2026-04-02-claude-code-notebooklm-infinite-memory.md` - Jack Roberts의 영상을 바탕으로, Claude Code와 NotebookLM을 연결해 세션 요약을 장기 기억처럼 재사용하고 토큰 비용을 줄이는 워크플로우를 정리합니다. unofficial skill 연결, enrichment, asset generation, wrap-up memory 저장 전략까지 단계별로 살펴봅니다.
