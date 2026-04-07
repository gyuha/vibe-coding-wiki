---
title: Karpathy의 LLM Wiki: RAG 대신 누적되는 영속적 위키라는 발상
type: source
tags: [llm, rag, workflow]
sources: [2026-04-06-karpathy-llm-wiki.md]
updated: 2026-04-07
---

# Karpathy의 LLM Wiki: RAG 대신 누적되는 영속적 위키라는 발상

Andrej Karpathy의 LLM Wiki gist와 GeekNews 요약을 바탕으로, raw source와 wiki 사이에 영속적 markdown 지식층을 두는 발상을 RAG와 비교해 정리합니다.

## 내용

Andrej Karpathy의 LLM Wiki gist와 GeekNews 요약을 바탕으로, raw source와 wiki 사이에 영속적 markdown 지식층을 두는 발상을 RAG와 비교해 정리합니다.

이 소스는 특정 도구나 개념을 실무 관점에서 요약한 문서다.
핵심 주제는 llm, rag, workflow 등이다.
주요 섹션은 1) 핵심 차이: RAG는 매번 다시 찾고, LLM Wiki는 한 번 쌓고 계속 유지한다, 2) 아키텍처는 의외로 단순하다: Raw sources, Wiki, Schema, 3) 운영은 세 가지 루프다: Ingest, Query, Lint, 4) index.md와 log.md가 사실상 경량 검색 엔진 역할을 한다 등으로 구성되어 있다.
Andrej Karpathy가 공개한 `LLM Wiki` 문서는 구현체가 아니라 패턴 문서에 가깝습니다. 핵심 주장은 단순합니다. 대부분의 RAG는 질문할 때마다 원문에서 관련 조각을 다시 찾고 다시 합성하지만, **LLM이 직접 유지하는 영속적 위키를 하나 두면 지식이 누적되고 복리처럼 쌓일 수 있다** 는 것입니다. [Karpathy gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) GeekNews도 이 포인트를 잘 요약하면서, 개인 지식 저장소·연구·독서·팀 위키 등으로 확장 가능한 패턴으로 소개했습니다. [GeekNews](https://news.hada.io/topic?id=28208)

## 관련 페이지

- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[concepts/automation-workflows]] - 수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.
- [[concepts/rag]] - 대규모 문서 기억과 회수를 다루는 검색 기반 구조다.
- [[concepts/llm-wiki]] - 영속적 마크다운 지식층으로 기억을 누적하는 패턴이다.

## 출처

- `raw/2026-04-06-karpathy-llm-wiki.md` - Andrej Karpathy의 LLM Wiki gist와 GeekNews 요약을 바탕으로, raw source와 wiki 사이에 영속적 markdown 지식층을 두는 발상을 RAG와 비교해 정리합니다.
