---
title: Claude Code로 AI 마케팅 팀 만들기: Agents와 Skills를 어디까지 분리해야 하나
type: source
tags: [claude-code, agents, skills]
sources: [2026-04-02-claude-code-ai-marketing-team-agents-skills.md]
updated: 2026-04-07
---

# Claude Code로 AI 마케팅 팀 만들기: Agents와 Skills를 어디까지 분리해야 하나

Grace Leung의 영상을 바탕으로, Claude Code 안에서 5개 에이전트와 12개 스킬로 AI 마케팅 팀을 설계하는 방법을 정리합니다. 반복 업무를 skill로 분해하고, agent 라우팅과 CLAUDE.md 규칙, Notion 작업 보드, 모바일 원격 제어까지 하나의 운영 루프로 연결하는 흐름을 살펴봅니다.

## 내용

Grace Leung의 영상을 바탕으로, Claude Code 안에서 5개 에이전트와 12개 스킬로 AI 마케팅 팀을 설계하는 방법을 정리합니다. 반복 업무를 skill로 분해하고, agent 라우팅과 CLAUDE.md 규칙, Notion 작업 보드, 모바일 원격 제어까지 하나의 운영 루프로 연결하는 흐름을 살펴봅니다.

이 소스는 사례 기반 워크플로우 문서다.
핵심 주제는 claude-code, agents, skills 등이다.
주요 섹션은 1) 출발점은 "마케팅 업무 목록"을 먼저 나누는 것이다, 2) 좋은 Skill은 프롬프트보다 컨텍스트와 레퍼런스에서 나온다, 3) Agent는 Skill 묶음이 아니라 "사고방식이 다른 팀원" 이다, 4) 팀이 실제로 굴러가려면 `CLAUDE.md` 에 라우팅 규칙이 들어가야 한다 등으로 구성되어 있다.
이 영상의 핵심은 Claude Code에 에이전트를 많이 만드는 법 자체보다, 마케팅 업무를 `skill -> agent -> team` 계층으로 조직하는 방법을 보여 준다는 데 있습니다. Grace Leung은 `Go Travel` 이라는 예시 브랜드를 두고, 반복 가능한 작업은 스킬로 만들고, 서로 다른 사고방식이 필요한 일만 에이전트로 분리한 뒤, 마지막에는 하나의 캠페인을 거의 자율적으로 굴리는 흐름까지 시연합니다 (근거: [t=5](https://youtu.be/yLXLHnD4fco?t=5), [t=128](https://youtu.be/yLXLHnD4fco?t=128), [t=491](https://youtu.be/yLXLHnD4fco?t=491), [t=766](https://youtu.be/yLXLHnD4fco?t=766)).

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/agent-orchestration]] - 여러 역할과 단계를 분리해 조율하는 구조를 다루는 개념이다.
- [[concepts/skills]] - 반복 작업을 재사용 가능한 운영 규칙으로 묶는 단위다.

## 출처

- `raw/2026-04-02-claude-code-ai-marketing-team-agents-skills.md` - Grace Leung의 영상을 바탕으로, Claude Code 안에서 5개 에이전트와 12개 스킬로 AI 마케팅 팀을 설계하는 방법을 정리합니다. 반복 업무를 skill로 분해하고, agent 라우팅과 CLAUDE.md 규칙, Notion 작업 보드, 모바일 원격 제어까지 하나의 운영 루프로 연결하는 흐름을 살펴봅니다.
