---
title: Multi-Agent Development
type: concept
tags: [agents, git, worktree]
sources: [2026-03-17-git-worktree-multi-agent-development-environment.md, 2026-03-05-ykdojo-claude-code-tips-dx-workflow.md, 2026-02-18-claude-code-tips-korean-translation.md]
updated: 2026-04-07
---

# Multi-Agent Development

Multi-agent development는 병렬 작업을 위해 에이전트, 브랜치, worktree, 로그 경계를 함께 설계하는 개발 운영 방식이다.

## 내용

이 위키의 관련 소스는 멀티 에이전트를 많이 띄우는 것 자체보다, 격리와 handoff를 어떻게 설계할지가 더 중요하다고 본다. git worktree, half-clone, handoff, tail 금지, 중간 로그 차단 같은 규칙이 여기에 속한다.
이 개념은 [[concepts/agent-orchestration]], [[concepts/context-budgeting]], [[concepts/testing-workflows]]와 함께 읽어야 실무적인 의미가 생긴다.

현재 위키에서는 3개 소스가 이 주제를 다룬다. 대표적으로 Git Worktree 예제로 익히기: 새 작업, 긴급 hotfix, 병렬 작업까지 한 번에, ykdojo/claude-code-tips 실전 운영 가이드: 46개 팁(0-45)을 워크플로우로 엮기, ykdojo/claude-code-tips 한글 번역·정리: 45개 팁(0~45) 실무 요약 등이 있다.

## 관련 페이지

- [[concepts/agent-orchestration]] - 여러 역할과 단계를 분리해 조율하는 구조를 다루는 개념이다.
- [[concepts/context-budgeting]] - 턴 비용, 스킬 설명 길이, 로그 오염 같은 예산 문제를 다룬다.
- [[concepts/testing-workflows]] - AI 생성 결과를 검증 루프로 묶는 운영 방식이다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[entities/gstack]] - 멀티 에이전트 팀 운영과 프레임워크 비교 문맥의 핵심 도구다.

## 등장 소스

- [[sources/2026-03-17-git-worktree-multi-agent-development-environment]] - Git 공식 문서와 KKamJi 글을 바탕으로, git worktree를 실제로 언제 어떻게 쓰는지 예제 중심으로 정리합니다. 새 브랜치 작업, 긴급 hotfix, 병렬 멀티 에이전트 운영, 정리와 복구까지 한 흐름으로 다룹니다.
- [[sources/2026-03-05-ykdojo-claude-code-tips-dx-workflow]] - ykdojo/claude-code-tips(46개 팁)을 단순 나열이 아니라 측정 - 컨텍스트 - 검증 - 격리 - 패키징 관점의 운영 워크플로우로 재구성합니다. status line 스크립트, handoff/half-clone, dx 플러그인, setup.sh까지 포함합니다.
- [[sources/2026-02-18-claude-code-tips-korean-translation]] - GitHub 저장소 ykdojo/claude-code-tips의 핵심 팁을 한국어로 번역하고, 실무 적용 기준으로 다시 구조화한 요약 가이드입니다.

## 출처

- `raw/2026-03-17-git-worktree-multi-agent-development-environment.md` - Git Worktree 예제로 익히기: 새 작업, 긴급 hotfix, 병렬 작업까지 한 번에
- `raw/2026-03-05-ykdojo-claude-code-tips-dx-workflow.md` - ykdojo/claude-code-tips 실전 운영 가이드: 46개 팁(0-45)을 워크플로우로 엮기
- `raw/2026-02-18-claude-code-tips-korean-translation.md` - ykdojo/claude-code-tips 한글 번역·정리: 45개 팁(0~45) 실무 요약
