---
title: 왜 gstack는 이렇게 빨리 퍼졌나: Claude Code를 팀처럼 움직이게 만드는 설계
type: source
tags: [claude-code, agents, skills]
sources: [2026-03-24-gstack-why-it-spread-fast.md]
updated: 2026-04-07
---

# 왜 gstack는 이렇게 빨리 퍼졌나: Claude Code를 팀처럼 움직이게 만드는 설계

2026-03-19에 올라온 오늘코드 영상을 바탕으로, gstack가 왜 빠르게 주목받았는지와 browse/runtime 설계가 어떤 trade-off 위에서 만들어졌는지 정리합니다.

## 내용

2026-03-19에 올라온 오늘코드 영상을 바탕으로, gstack가 왜 빠르게 주목받았는지와 browse/runtime 설계가 어떤 trade-off 위에서 만들어졌는지 정리합니다.

이 소스는 특정 도구나 개념을 실무 관점에서 요약한 문서다.
핵심 주제는 claude-code, agents, skills 등이다.
주요 섹션은 1) gstack가 빠르게 퍼진 이유는 "더 좋은 답변"보다 "더 좋은 작업 순서"를 줬기 때문이다, 2) 핵심 DNA는 역할 분리, 완전성 지향, 거버넌스, 테스트 우선이다, 3) browse 설계가 중요한 이유는 브라우저를 "도구 호출"이 아니라 "지속 상태 런타임"으로 봤기 때문이다, 4) accessibility tree와 daemon model이 browse를 실전형으로 만든다 등으로 구성되어 있다.
gstack를 그냥 "Claude Code용 스킬 모음"으로 보면 이 프로젝트의 핵심을 놓치기 쉽습니다. 이 영상이 보여 주는 진짜 포인트는, 하나의 에이전트에게 모든 일을 몰아주는 대신 CEO, 엔지니어링 매니저, QA, 릴리즈 엔지니어처럼 역할을 분리하고 그 순서를 워크플로로 고정했다는 점입니다. 발표자는 이를 Garry Tan의 노하우를 Markdown 스킬로 빌려 오는 경험이라고 설명하고, 실제로 기획부터 브라우저 QA, 회고까지를 하나의 개발 루프로 연결해 보여 줍니다 ([t=135](https://youtu.be/vfn_Ezu1qfk?t=135), [t=154](https://youtu.be/vfn_Ezu1qfk?t=154), [t=330](https://youtu.be/vfn_Ezu1qfk?t=330)).

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/agent-orchestration]] - 여러 역할과 단계를 분리해 조율하는 구조를 다루는 개념이다.
- [[concepts/skills]] - 반복 작업을 재사용 가능한 운영 규칙으로 묶는 단위다.
- [[concepts/claude-code-frameworks]] - Claude Code 위 운영 레이어들을 비교하는 개념이다.
- [[entities/gstack]] - 멀티 에이전트 팀 운영과 프레임워크 비교 문맥의 핵심 도구다.

## 출처

- `raw/2026-03-24-gstack-why-it-spread-fast.md` - 2026-03-19에 올라온 오늘코드 영상을 바탕으로, gstack가 왜 빠르게 주목받았는지와 browse/runtime 설계가 어떤 trade-off 위에서 만들어졌는지 정리합니다.
