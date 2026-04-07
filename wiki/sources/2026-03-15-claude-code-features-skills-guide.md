---
title: Claude Code 기능 가이드: Memory, Slash Commands, Agents, Skills, Hooks, Plugins를 언제 써야 할까
type: source
tags: [claude-code, skills, agents]
sources: [2026-03-15-claude-code-features-skills-guide.md]
updated: 2026-04-07
---

# Claude Code 기능 가이드: Memory, Slash Commands, Agents, Skills, Hooks, Plugins를 언제 써야 할까

ProductTalk의 Claude Code 기능 가이드를 바탕으로 Markdown files, slash commands, agents, skills, hooks, plugins의 용도를 정리하고, 최신 공식 문서 기준으로 slash commands가 skills와 어떻게 통합되었는지 함께 설명합니다.

## 내용

ProductTalk의 Claude Code 기능 가이드를 바탕으로 Markdown files, slash commands, agents, skills, hooks, plugins의 용도를 정리하고, 최신 공식 문서 기준으로 slash commands가 skills와 어떻게 통합되었는지 함께 설명합니다.

이 소스는 실전 가이드 성격의 문서다.
핵심 주제는 claude-code, skills, agents 등이다.
주요 섹션은 1) 먼저 모델부터 바로잡기: 지금은 "slash commands" 보다 "skills" 중심으로 봐야 한다, 2) Markdown files: Claude에게 장기 기억과 작업 맥락을 주는 가장 기본적인 레이어, 3) Slash commands: 반복 작업을 내가 명시적으로 꺼내 쓰는 가장 쉬운 표면, 4) Agents: 컨텍스트 윈도우를 비우고, 같은 작업을 병렬로 돌리는 가속 장치 등으로 구성되어 있다.
ProductTalk의 글은 Claude Code를 이루는 building block을 6개로 나눠 설명합니다.<br>Markdown files, slash commands, agents, skills, hooks, plugins를 각각 언제 써야 하는지 사용자 관점에서 매우 잘 정리한 글입니다.<br>특히 "무엇을 어떤 상황에서 꺼내 써야 하는가"라는 실전 감각을 잡는 데 도움이 됩니다.

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/agent-orchestration]] - 여러 역할과 단계를 분리해 조율하는 구조를 다루는 개념이다.
- [[concepts/skills]] - 반복 작업을 재사용 가능한 운영 규칙으로 묶는 단위다.

## 출처

- `raw/2026-03-15-claude-code-features-skills-guide.md` - ProductTalk의 Claude Code 기능 가이드를 바탕으로 Markdown files, slash commands, agents, skills, hooks, plugins의 용도를 정리하고, 최신 공식 문서 기준으로 slash commands가 skills와 어떻게 통합되었는지 함께 설명합니다.
