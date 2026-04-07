---
title: Claude Code Frameworks
type: concept
tags: [frameworks, claude-code, orchestration]
sources: [2026-04-05-superpowers-plugin-claude-code-guide.md, 2026-04-02-gstack-vs-harness-engineering-practical-view.md, 2026-04-02-claude-code-three-frameworks-gsd-gstack-superpowers.md, 2026-03-24-gstack-why-it-spread-fast.md, 2026-03-23-gstack-claude-code-skills.md, 2026-03-16-superpowers-skills-persuasion-science.md, 2026-03-16-claude-code-superpowers-guide.md, 2026-03-15-claude-code-frameworks-gsd-omc-superpowers.md, 2026-03-15-claude-code-frameworks-10-guide.md, 2026-03-13-get-shit-done-spec-driven-development-system.md]
updated: 2026-04-07
---

# Claude Code Frameworks

Claude Code frameworks는 GSD, GStack, Superpowers, claude-howto 같은 운영 레이어를 묶어 비교하는 개념이다.

## 내용

프레임워크 관련 소스들은 모두 Claude Code 정확도와 운영 품질을 높이려는 시도지만, 각각 제약하는 대상이 다르다고 설명한다. 어떤 것은 프로세스와 검증을, 어떤 것은 컨텍스트와 스킬을, 어떤 것은 팀 오케스트레이션을 강조한다.
따라서 프레임워크 비교는 도구 취향보다 문제 설정의 차이를 읽는 작업이다. [[entities/gstack]], [[entities/superpowers]], [[concepts/skills]], [[concepts/harness-design]]이 핵심 연결점이다.

현재 위키에서는 10개 소스가 이 주제를 다룬다. 대표적으로 Claude Code Superpowers 플러그인 완전 정복 가이드, GStack과 Harness Engineering, 진짜 중요한 건 이름이 아니라 문제 설정이다, Claude Code 정확도를 높이는 세 가지 프레임워크: GSD, GStack, Superpowers를 어떻게 함께 볼까 등이 있다.

## 관련 페이지

- [[entities/gstack]] - 멀티 에이전트 팀 운영과 프레임워크 비교 문맥의 핵심 도구다.
- [[entities/superpowers]] - 스킬 기반 운영 레이어를 대표하는 프레임워크다.
- [[concepts/skills]] - 반복 작업을 재사용 가능한 운영 규칙으로 묶는 단위다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.

## 등장 소스

- [[sources/2026-04-05-superpowers-plugin-claude-code-guide]] - Claude Code의 Superpowers 플러그인을 깊이 파헤칩니다. 브레인스토밍부터 TDD, 코드 리뷰, 비주얼 컴패니언까지 14개 스킬과 7단계 워크플로우를 완전히 이해하고 실무에 적용하는 방법을 안내합니다.
- [[sources/2026-04-02-gstack-vs-harness-engineering-practical-view]] - Jay Choi의 영상을 바탕으로, GStack과 Harness Engineering을 유행하는 AI 코딩 용어가 아니라 실제 문제를 푸는 설계 방식으로 해석합니다. 역할 분리, 컨텍스트 관리, 자기 평가 한계, 프로젝트 규칙 전달 문제를 어떻게 다루는지 정리합니다.
- [[sources/2026-04-02-claude-code-three-frameworks-gsd-gstack-superpowers]] - Eric Tech의 영상을 바탕으로, Claude Code 정확도를 높이기 위해 커뮤니티가 만든 세 가지 프레임워크 GSD, GStack, Superpowers를 비교합니다. 각각이 프로세스, 컨텍스트, 관점 중 무엇을 제약하는지와 함께 조합해서 쓰는 방법까지 정리합니다.
- [[sources/2026-03-24-gstack-why-it-spread-fast]] - 2026-03-19에 올라온 오늘코드 영상을 바탕으로, gstack가 왜 빠르게 주목받았는지와 browse/runtime 설계가 어떤 trade-off 위에서 만들어졌는지 정리합니다.
- [[sources/2026-03-23-gstack-claude-code-skills]] - 오늘코드 영상과 garrytan/gstack 공식 문서를 바탕으로, gstack의 역할 기반 워크플로, browse 아키텍처, accessibility ref 시스템, 그리고 실전 적용 포인트를 정리합니다.
- [[sources/2026-03-16-superpowers-skills-persuasion-science]] - Jesse Vincent의 Superpowers 프레임워크를 통해 살펴보는 에이전트 스킬(Skills)의 본질, 세션 부트스트랩, 그리고 설득 원칙을 활용한 에이전트 제어 전략.
- [[sources/2026-03-16-claude-code-superpowers-guide]] - 하리아빠 영상 내용을 바탕으로 obra/superpowers가 왜 질문-계획-TDD-서브에이전트-리뷰 흐름을 강제하는지, 실제 데모와 운영 팁까지 정리합니다.
- [[sources/2026-03-15-claude-code-frameworks-gsd-omc-superpowers]] - GSD, oh-my-claudecode, Superpowers를 같은 선에서 비교하면 자주 헷갈립니다. 세 도구의 철학, 아키텍처, 강점, 약점, 그리고 PM-Skills와의 궁합까지 한 번에 정리합니다.
- [[sources/2026-03-15-claude-code-frameworks-10-guide]] - GSD, oh-my-claudecode, Superpowers와 비슷한 Claude Code 개발 프레임워크 10가지를 프로젝트 분해, 오케스트레이션, 특화 스킬 관점에서 정리합니다.
- [[sources/2026-03-13-get-shit-done-spec-driven-development-system]] - Claude Code, OpenCode, Gemini CLI, Codex를 위한 가볍고 강력한 메타 프롬프팅 및 컨텍스트 엔지니어링 시스템인 GSD를 소개합니다.

## 출처

- `raw/2026-04-05-superpowers-plugin-claude-code-guide.md` - Claude Code Superpowers 플러그인 완전 정복 가이드
- `raw/2026-04-02-gstack-vs-harness-engineering-practical-view.md` - GStack과 Harness Engineering, 진짜 중요한 건 이름이 아니라 문제 설정이다
- `raw/2026-04-02-claude-code-three-frameworks-gsd-gstack-superpowers.md` - Claude Code 정확도를 높이는 세 가지 프레임워크: GSD, GStack, Superpowers를 어떻게 함께 볼까
- `raw/2026-03-24-gstack-why-it-spread-fast.md` - 왜 gstack는 이렇게 빨리 퍼졌나: Claude Code를 팀처럼 움직이게 만드는 설계
- `raw/2026-03-23-gstack-claude-code-skills.md` - gstack 분석: Garry Tan의 Claude Code Skills는 어떻게 AI를 가상 엔지니어링 팀으로 바꾸는가
- `raw/2026-03-16-superpowers-skills-persuasion-science.md` - Superpowers: 스킬(Skills)이라는 추상화와 설득의 과학
- `raw/2026-03-16-claude-code-superpowers-guide.md` - Claude Code Superpowers 가이드: 질문, 계획, TDD, 서브에이전트를 자동 흐름으로 묶는 법
- `raw/2026-03-15-claude-code-frameworks-gsd-omc-superpowers.md` - Claude Code 프레임워크 비교: GSD, oh-my-claudecode, Superpowers 중 무엇을 써야 할까
- `raw/2026-03-15-claude-code-frameworks-10-guide.md` - Claude Code 개발 프레임워크 10선: GSD, oh-my-claudecode, Superpowers와 비슷한 시스템 총정리
- `raw/2026-03-13-get-shit-done-spec-driven-development-system.md` - GSD - AI 코드 개발을 위한 컨텍스트 엔지니어링 및 스펙 기반 개발 시스템
