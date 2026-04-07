---
title: gstack 분석: Garry Tan의 Claude Code Skills는 어떻게 AI를 가상 엔지니어링 팀으로 바꾸는가
type: source
tags: [claude-code, skills, workflow]
sources: [2026-03-23-gstack-claude-code-skills.md]
updated: 2026-04-07
---

# gstack 분석: Garry Tan의 Claude Code Skills는 어떻게 AI를 가상 엔지니어링 팀으로 바꾸는가

오늘코드 영상과 garrytan/gstack 공식 문서를 바탕으로, gstack의 역할 기반 워크플로, browse 아키텍처, accessibility ref 시스템, 그리고 실전 적용 포인트를 정리합니다.

## 내용

오늘코드 영상과 garrytan/gstack 공식 문서를 바탕으로, gstack의 역할 기반 워크플로, browse 아키텍처, accessibility ref 시스템, 그리고 실전 적용 포인트를 정리합니다.

이 소스는 분석·해설 성격의 문서다.
핵심 주제는 claude-code, skills, workflow 등이다.
주요 섹션은 1) gstack가 빠르게 퍼진 이유는 "더 잘 코딩하는 AI"보다 "더 잘 일하는 팀"을 만들기 때문이다, 2) 핵심 아이디어는 Claude Code를 "역할 기반 스프린트 시스템"으로 바꾸는 것이다, 3) browse 아키텍처의 핵심은 Bun + daemon + plain text 입출력이다, 4) DOM 주입이 아니라 accessibility tree + ref 시스템을 택한 이유가 영리하다 등으로 구성되어 있다.
gstack가 흥미로운 이유는 "Claude Code에 좋은 프롬프트 몇 개를 얹었다" 수준이 아니기 때문입니다. 이 영상이 보여 주는 핵심은 **제품 기획, 엔지니어링 리뷰, QA, 배포, 회고를 각각 다른 역할로 분리해 AI를 한 명의 조수에서 하나의 팀처럼 운영하는 방식** 입니다. 발표자는 이를 Garry Tan의 경험과 노하우를 Markdown 스킬로 빌려 오는 느낌이라고 설명하고, 실제로 `/plan-ceo-review`부터 `/retro`까지를 하나의 개발 사이클로 묶어 보여 줍니다 (근거: [t=120](https://youtu.be/vfn_Ezu1qfk?t=120), [t=154](https://youtu.be/vfn_Ezu1qfk?t=154), [t=330](https://youtu.be/vfn_Ezu1qfk?t=330)).

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[concepts/automation-workflows]] - 수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.
- [[concepts/skills]] - 반복 작업을 재사용 가능한 운영 규칙으로 묶는 단위다.
- [[concepts/claude-code-frameworks]] - Claude Code 위 운영 레이어들을 비교하는 개념이다.
- [[entities/gstack]] - 멀티 에이전트 팀 운영과 프레임워크 비교 문맥의 핵심 도구다.

## 출처

- `raw/2026-03-23-gstack-claude-code-skills.md` - 오늘코드 영상과 garrytan/gstack 공식 문서를 바탕으로, gstack의 역할 기반 워크플로, browse 아키텍처, accessibility ref 시스템, 그리고 실전 적용 포인트를 정리합니다.
