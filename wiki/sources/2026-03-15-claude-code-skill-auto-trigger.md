---
title: Claude Code 스킬 자동 발동 가이드
type: source
tags: [claude-code, skills, anthropic]
sources: [2026-03-15-claude-code-skill-auto-trigger.md]
updated: 2026-04-07
---

# Claude Code 스킬 자동 발동 가이드

Claude Code에서 스킬이 자동으로 발동되도록 설계하는 방법을 다룹니다. 스킬 description 작성법, CLAUDE.md 설정, hooks와의 차이점을 실전 예시와 함께 정리했습니다.

## 내용

Claude Code에서 스킬이 자동으로 발동되도록 설계하는 방법을 다룹니다. 스킬 description 작성법, CLAUDE.md 설정, hooks와의 차이점을 실전 예시와 함께 정리했습니다.

이 소스는 실전 가이드 성격의 문서다.
핵심 주제는 claude-code, skills, anthropic 등이다.
주요 섹션은 핵심 요약, 스킬이 안 뜰 때 점검 순서, 전체 아키텍처 이해하기, 환경 세팅하기 등으로 구성되어 있다.
**스킬 자동 발동은 '좋은 skill 설명 + 좋은 시작 프롬프트 + 적절한 프로젝트 메모리 + 필요한 곳만 수동 호출' 조합일 때 가장 잘 됩니다.**

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/skills]] - 반복 작업을 재사용 가능한 운영 규칙으로 묶는 단위다.
- [[entities/anthropic]] - Claude 생태계와 운영 원칙의 배경 조직이다.

## 출처

- `raw/2026-03-15-claude-code-skill-auto-trigger.md` - Claude Code에서 스킬이 자동으로 발동되도록 설계하는 방법을 다룹니다. 스킬 description 작성법, CLAUDE.md 설정, hooks와의 차이점을 실전 예시와 함께 정리했습니다.
