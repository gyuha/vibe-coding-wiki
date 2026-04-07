---
title: Design Spec Files
type: concept
tags: [design, spec, markdown]
sources: [2026-04-05-design-md-ai-agent-design-system.md, 2026-03-18-agents-md-site-open-standard-guide.md]
updated: 2026-04-07
---

# Design Spec Files

Design spec files는 AGENTS.md, DESIGN.md처럼 에이전트가 지켜야 할 규칙과 스타일을 플레인텍스트로 명세하는 파일 패턴이다.

## 내용

이 위키에서 spec file 계열 문서는 README와 분리된 에이전트용 규칙 파일이라는 관점을 공유한다. 공통 규칙, 디자인 언어, 팀 운영 표준, UI 시스템 제약을 텍스트로 남겨 여러 에이전트가 동일한 문맥을 읽게 만든다.
따라서 이 개념은 [[concepts/harness-design]], [[concepts/skills]], [[concepts/prompt-constraints]]와 긴밀히 연결된다.

현재 위키에서는 2개 소스가 이 주제를 다룬다. 대표적으로 DESIGN.md: AI 에이전트를 위한 디자인 시스템 명세 파일, agents.md 사이트가 보여 준 AGENTS.md의 실제 쓰임새: 왜 '에이전트용 README'가 표준 언어가 됐는가 등이 있다.

## 관련 페이지

- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[concepts/skills]] - 반복 작업을 재사용 가능한 운영 규칙으로 묶는 단위다.
- [[concepts/prompt-constraints]] - 행동 범위를 좁히는 프롬프트 설계 원칙과 연결된다.
- [[concepts/context-engineering]] - 무엇을 얼마나 어떤 형식으로 보여 줄지 설계하는 작업이다.
- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.

## 등장 소스

- [[sources/2026-04-05-design-md-ai-agent-design-system]] - Google Stitch가 도입한 DESIGN.md 개념과 55개 이상의 실제 사이트 디자인 시스템을 담은 awesome-design-md 컬렉션을 소개합니다. AI 에이전트가 일관된 UI를 생성하도록 돕는 플레인텍스트 디자인 명세의 구조와 활용법을 정리합니다.
- [[sources/2026-03-18-agents-md-site-open-standard-guide]] - agents.md 사이트 본문을 바탕으로, AGENTS.md가 왜 README와 분리된 오픈 포맷으로 제안되는지와 여러 코딩 에이전트 사이에서 어떻게 공통 규칙 파일로 작동하는지 정리합니다.

## 출처

- `raw/2026-04-05-design-md-ai-agent-design-system.md` - DESIGN.md: AI 에이전트를 위한 디자인 시스템 명세 파일
- `raw/2026-03-18-agents-md-site-open-standard-guide.md` - agents.md 사이트가 보여 준 AGENTS.md의 실제 쓰임새: 왜 '에이전트용 README'가 표준 언어가 됐는가
