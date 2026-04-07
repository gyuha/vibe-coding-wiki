---
title: Claude Code Hooks 완전 정복: 이벤트/결정 제어/비동기까지 한 번에 이해하기
type: source
tags: [claude-code, hooks, automation]
sources: [2026-03-05-claude-code-hooks.md]
updated: 2026-04-07
---

# Claude Code Hooks 완전 정복: 이벤트/결정 제어/비동기까지 한 번에 이해하기

Claude Code Hooks의 이벤트 라이프사이클, 설정 스키마, matcher, 종료 코드와 JSON 결정 제어, prompt/agent/HTTP/async 훅의 제약과 실전 패턴을 공식 문서 근거로 정리합니다.

## 내용

Claude Code Hooks의 이벤트 라이프사이클, 설정 스키마, matcher, 종료 코드와 JSON 결정 제어, prompt/agent/HTTP/async 훅의 제약과 실전 패턴을 공식 문서 근거로 정리합니다.

이 소스는 실전 가이드 성격의 문서다.
핵심 주제는 claude-code, hooks, automation 등이다.
주요 섹션은 Hook 라이프사이클: 언제 어떤 일이 일어나나, 구성 스키마: 이벤트 -> matcher 그룹 -> 훅 핸들러, 실행 규칙: 병렬 실행 + 동일 핸들러 중복 제거, 입출력과 결정 제어: Exit code vs JSON 등으로 구성되어 있다.
Claude Code의 hooks는 “언젠가 LLM이 알아서 하겠지”가 아니라, 특정 시점에 특정 검사를 반드시 실행하도록 만드는 장치입니다. 이 글은 공식 문서의 참조 스키마를 기준으로, 어떤 이벤트가 있고(언제 발화하고), matcher가 무엇을 필터링하며, 훅이 어떤 방식으로 Claude Code의 동작을 *허용/차단/계속 작업 유도* 할 수 있는지까지 한 번에 정리합니다.

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[concepts/automation-workflows]] - 수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.
- [[concepts/hooks]] - 실행 시점 검증과 가드레일을 자동화하는 장치다.

## 출처

- `raw/2026-03-05-claude-code-hooks.md` - Claude Code Hooks의 이벤트 라이프사이클, 설정 스키마, matcher, 종료 코드와 JSON 결정 제어, prompt/agent/HTTP/async 훅의 제약과 실전 패턴을 공식 문서 근거로 정리합니다.
