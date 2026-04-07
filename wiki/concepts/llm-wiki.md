---
title: LLM Wiki
type: concept
tags: [llm, wiki, persistent-memory]
sources: [2026-04-06-karpathy-llm-wiki.md]
updated: 2026-04-07
---

# LLM Wiki

LLM Wiki는 raw source와 최종 답변 사이에 영속적 마크다운 지식층을 두어 기억과 정리를 누적하는 방식이다.

## 내용

이 개념은 RAG 대체재라기보다 장기 축적 가능한 메모리 레이어라는 점에서 중요하다. 사람이 원본을 큐레이션하고, LLM이 요약·교차 참조·색인을 담당하는 구조가 핵심이다.
현재 작업 중인 이 저장소 자체도 같은 패턴을 따른다. 그래서 [[concepts/context-engineering]], [[concepts/rag]], [[concepts/design-spec-files]]와 자연스럽게 연결된다.

현재 위키에서는 1개 소스가 이 주제를 다룬다. 대표적으로 Karpathy의 LLM Wiki: RAG 대신 누적되는 영속적 위키라는 발상 등이 있다.

## 관련 페이지

- [[concepts/context-engineering]] - 무엇을 얼마나 어떤 형식으로 보여 줄지 설계하는 작업이다.
- [[concepts/rag]] - 대규모 문서 기억과 회수를 다루는 검색 기반 구조다.
- [[concepts/design-spec-files]] - 에이전트용 운영 규칙과 디자인 언어를 담는 명세 파일 패턴이다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[entities/notebooklm]] - 장기 기억과 리서치 자동화 문맥의 외부 연구 도구다.

## 등장 소스

- [[sources/2026-04-06-karpathy-llm-wiki]] - Andrej Karpathy의 LLM Wiki gist와 GeekNews 요약을 바탕으로, raw source와 wiki 사이에 영속적 markdown 지식층을 두는 발상을 RAG와 비교해 정리합니다.

## 출처

- `raw/2026-04-06-karpathy-llm-wiki.md` - Karpathy의 LLM Wiki: RAG 대신 누적되는 영속적 위키라는 발상
