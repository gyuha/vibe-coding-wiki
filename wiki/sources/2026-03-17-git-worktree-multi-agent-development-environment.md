---
title: Git Worktree 예제로 익히기: 새 작업, 긴급 hotfix, 병렬 작업까지 한 번에
type: source
tags: [agents, git, automation]
sources: [2026-03-17-git-worktree-multi-agent-development-environment.md]
updated: 2026-04-07
---

# Git Worktree 예제로 익히기: 새 작업, 긴급 hotfix, 병렬 작업까지 한 번에

Git 공식 문서와 KKamJi 글을 바탕으로, git worktree를 실제로 언제 어떻게 쓰는지 예제 중심으로 정리합니다. 새 브랜치 작업, 긴급 hotfix, 병렬 멀티 에이전트 운영, 정리와 복구까지 한 흐름으로 다룹니다.

## 내용

Git 공식 문서와 KKamJi 글을 바탕으로, git worktree를 실제로 언제 어떻게 쓰는지 예제 중심으로 정리합니다. 새 브랜치 작업, 긴급 hotfix, 병렬 멀티 에이전트 운영, 정리와 복구까지 한 흐름으로 다룹니다.

이 소스는 특정 도구나 개념을 실무 관점에서 요약한 문서다.
핵심 주제는 agents, git, automation 등이다.
주요 섹션은 1) 가장 기본적인 예제: 새 기능 작업을 현재 작업과 분리하기, 2) 공식 문서 대표 예제: 작업 도중 긴급 hotfix가 들어왔을 때, 3) 기존 브랜치를 다른 폴더로 체크아웃하는 예제와 `detached HEAD` 함정, 4) 멀티 에이전트 / 병렬 작업 예제: 역할별로 worktree를 나누기 등으로 구성되어 있다.
`git worktree` 는 설명으로 이해하는 것보다, "언제 어떤 명령을 치면 어떤 상황이 풀리는가" 로 익히는 편이 훨씬 빠릅니다. 실제로 이 기능이 가장 빛나는 순간은 새 기능 개발을 분리할 때, 작업 도중 긴급 hotfix가 들어왔을 때, 또는 여러 에이전트와 병렬로 브랜치를 나눠 작업할 때입니다.

## 관련 페이지

- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[concepts/agent-orchestration]] - 여러 역할과 단계를 분리해 조율하는 구조를 다루는 개념이다.
- [[concepts/automation-workflows]] - 수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.
- [[concepts/multi-agent-development]] - 병렬 에이전트 작업의 격리와 handoff를 다루는 운영 방식이다.

## 출처

- `raw/2026-03-17-git-worktree-multi-agent-development-environment.md` - Git 공식 문서와 KKamJi 글을 바탕으로, git worktree를 실제로 언제 어떻게 쓰는지 예제 중심으로 정리합니다. 새 브랜치 작업, 긴급 hotfix, 병렬 멀티 에이전트 운영, 정리와 복구까지 한 흐름으로 다룹니다.
