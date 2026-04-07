---
title: Prompt Engineering
type: concept
tags: [prompt-engineering, instructions, control]
sources: [2026-04-07-claude-code-leak-7-prompt-principles.md, 2026-03-23-impeccable-design-language-ai-harnesses.md, 2026-02-18-claude-code-100x-usage-guide.md]
updated: 2026-04-07
---

# Prompt Engineering

Prompt engineering은 모델에게 작업 목표와 제약을 전달하는 문장 설계이지만, 이 위키에서는 운영 규칙과 검증까지 포함한 제어 기술로 다뤄진다.

## 내용

프롬프트 관련 소스들은 예쁜 문장을 만드는 법보다 행동 범위를 좁히고 우회 경로를 막는 법에 집중한다. DO & DON'T, 반복 배치, 태그 기반 사고 숨김, 트리거 문구처럼 제어 장치가 중요하게 다뤄진다.
따라서 이 개념은 [[concepts/prompt-constraints]], [[concepts/verification-gate]], [[concepts/skills]]과 직접 연결된다.

현재 위키에서는 3개 소스가 이 주제를 다룬다. 대표적으로 유출된 Claude Code 소스에서 읽은 7가지 프롬프트 원칙, Impeccable 분석: AI 하네스에 디자인 언어를 주입하는 1개 스킬과 20개 명령, 클로드 코드, 이렇게 쓰면 생산성이 벌어진다: 30일 실전에서 뽑은 핵심 원칙 등이 있다.

## 관련 페이지

- [[concepts/prompt-constraints]] - 행동 범위를 좁히는 프롬프트 설계 원칙과 연결된다.
- [[concepts/verification-gate]] - 완료 선언 전에 실행과 확인을 강제하는 품질 게이트다.
- [[concepts/skills]] - 반복 작업을 재사용 가능한 운영 규칙으로 묶는 단위다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.

## 등장 소스

- [[sources/2026-04-07-claude-code-leak-7-prompt-principles]] - 샘 호트만의 영상을 바탕으로, 유출된 Claude Code 소스를 기술 복제 관점이 아니라 Anthropic이 AI에게 어떻게 지시했는지를 보여주는 7가지 프롬프트·컨텍스트 설계 원칙으로 정리합니다.
- [[sources/2026-03-23-impeccable-design-language-ai-harnesses]] - pbakaus/impeccable 저장소와 공식 사이트를 바탕으로, Impeccable이 Anthropic의 frontend-design를 어떻게 확장하고, 왜 여러 AI 하네스에 맞춘 디자인 운영 레이어로 읽어야 하는지 정리합니다.
- [[sources/2026-02-18-claude-code-100x-usage-guide]] - 메이커 에반 영상(클로드 이렇게 쓰면 100배 차이 납니다)을 바탕으로, Claude Code를 시스템처럼 운용하기 위한 설정/기억/훅/프로젝트 구조 원칙을 실무 관점에서 정리했습니다.

## 출처

- `raw/2026-04-07-claude-code-leak-7-prompt-principles.md` - 유출된 Claude Code 소스에서 읽은 7가지 프롬프트 원칙
- `raw/2026-03-23-impeccable-design-language-ai-harnesses.md` - Impeccable 분석: AI 하네스에 디자인 언어를 주입하는 1개 스킬과 20개 명령
- `raw/2026-02-18-claude-code-100x-usage-guide.md` - 클로드 코드, 이렇게 쓰면 생산성이 벌어진다: 30일 실전에서 뽑은 핵심 원칙
