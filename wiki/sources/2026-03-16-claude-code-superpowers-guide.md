---
title: Claude Code Superpowers 가이드: 질문, 계획, TDD, 서브에이전트를 자동 흐름으로 묶는 법
type: source
tags: [claude-code, skills, superpowers]
sources: [2026-03-16-claude-code-superpowers-guide.md]
updated: 2026-04-07
---

# Claude Code Superpowers 가이드: 질문, 계획, TDD, 서브에이전트를 자동 흐름으로 묶는 법

하리아빠 영상 내용을 바탕으로 obra/superpowers가 왜 질문-계획-TDD-서브에이전트-리뷰 흐름을 강제하는지, 실제 데모와 운영 팁까지 정리합니다.

## 내용

하리아빠 영상 내용을 바탕으로 obra/superpowers가 왜 질문-계획-TDD-서브에이전트-리뷰 흐름을 강제하는지, 실제 데모와 운영 팁까지 정리합니다.

이 소스는 실전 가이드 성격의 문서다.
핵심 주제는 claude-code, skills, superpowers 등이다.
주요 섹션은 1) 왜 Superpowers는 "바로 코딩"보다 질문과 설계를 먼저 강제할까, 2) 영상이 보여 주는 핵심 워크플로: brainstorming -> plan -> subagents -> TDD -> review, 3) 설치와 데모가 보여 준 현실적인 포인트, 4) 코드 리뷰와 커스텀 스킬 확장까지 이어지는 운영 모델 등으로 구성되어 있다.
Claude Code를 오래 쓰다 보면 한 가지 패턴이 반복됩니다. 요청을 던지면 바로 코딩은 시작되는데, 질문이 부족하고 설계가 얕으면 결국 버그 수정과 방향 수정에 더 많은 시간을 쓰게 됩니다.<br>이 영상이 소개하는 `obra/superpowers` 의 핵심은 바로 그 지점을 바꾸는 데 있습니다. **"바로 구현" 대신 질문, 설계, 계획, 테스트, 리뷰를 먼저 강제하는 흐름을 스킬 프레임워크로 만든 것** 이라는 점이 핵심입니다. [근거 영상](https://youtu.be/308zzinIVSA?t=225)

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/skills]] - 반복 작업을 재사용 가능한 운영 규칙으로 묶는 단위다.
- [[concepts/testing-workflows]] - AI 생성 결과를 검증 루프로 묶는 운영 방식이다.
- [[concepts/claude-code-frameworks]] - Claude Code 위 운영 레이어들을 비교하는 개념이다.
- [[entities/superpowers]] - 스킬 기반 운영 레이어를 대표하는 프레임워크다.

## 출처

- `raw/2026-03-16-claude-code-superpowers-guide.md` - 하리아빠 영상 내용을 바탕으로 obra/superpowers가 왜 질문-계획-TDD-서브에이전트-리뷰 흐름을 강제하는지, 실제 데모와 운영 팁까지 정리합니다.
