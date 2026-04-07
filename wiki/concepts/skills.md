---
title: Skills
type: concept
tags: [skills, workflow, reuse]
sources: [2026-04-05-superpowers-plugin-claude-code-guide.md, 2026-04-05-best-claude-code-github-repos-2026.md, 2026-04-02-claude-code-ai-marketing-team-agents-skills.md, 2026-04-01-mcp-vs-skills-cli-cost-governance.md, 2026-04-01-claude-howto-complete-guide.md, 2026-03-24-gstack-why-it-spread-fast.md, 2026-03-23-impeccable-design-language-ai-harnesses.md, 2026-03-23-gstack-claude-code-skills.md, 2026-03-23-claude-code-skill-creators-patterns.md, 2026-03-18-claude-code-skill-autoresearch.md, 2026-03-16-superpowers-skills-persuasion-science.md, 2026-03-16-claude-code-superpowers-guide.md, 2026-03-15-claude-code-skill-auto-trigger.md, 2026-03-15-claude-code-frameworks-gsd-omc-superpowers.md, 2026-03-15-claude-code-features-skills-guide.md, 2026-03-14-pm-skills-ko-guide.md, 2026-03-12-pm-skills-marketplace.md, 2026-03-08-ui-ux-pro-max-skill.md, 2026-03-05-ai-skills-9-essential.md, 2026-02-21-anthropic-skills-complete-guide.md]
updated: 2026-04-07
---

# Skills

Skills는 반복 작업을 짧은 설명과 실행 규칙으로 포장해 에이전트가 재사용하도록 만드는 운영 단위다.

## 내용

이 위키의 skills 관련 소스들은 스킬을 단순 텍스트 조각보다 워크플로우 패키지로 설명한다. description 트리거, 사용 조건, 테스트, 배포, 팀 표준화, 프레임워크 조합이 핵심 주제다.
스킬은 많이 만드는 것보다 짧고 정확한 설명, 좋은 경계, 적절한 자동 트리거가 더 중요하다는 시각도 반복된다. 그래서 [[concepts/prompt-constraints]], [[concepts/context-budgeting]], [[concepts/harness-design]]과 함께 읽을 필요가 있다.

현재 위키에서는 20개 소스가 이 주제를 다룬다. 대표적으로 Claude Code Superpowers 플러그인 완전 정복 가이드, 2026년에 주목할 Claude Code GitHub 저장소 12선, Claude Code로 AI 마케팅 팀 만들기: Agents와 Skills를 어디까지 분리해야 하나 등이 있다.

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/prompt-constraints]] - 행동 범위를 좁히는 프롬프트 설계 원칙과 연결된다.
- [[concepts/context-budgeting]] - 턴 비용, 스킬 설명 길이, 로그 오염 같은 예산 문제를 다룬다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[concepts/claude-code-frameworks]] - Claude Code 위 운영 레이어들을 비교하는 개념이다.

## 등장 소스

- [[sources/2026-04-05-superpowers-plugin-claude-code-guide]] - Claude Code의 Superpowers 플러그인을 깊이 파헤칩니다. 브레인스토밍부터 TDD, 코드 리뷰, 비주얼 컴패니언까지 14개 스킬과 7단계 워크플로우를 완전히 이해하고 실무에 적용하는 방법을 안내합니다.
- [[sources/2026-04-05-best-claude-code-github-repos-2026]] - 링크 오류와 중복 추천을 정리하고, 2026년 기준 Claude Code 생태계에서 실제로 참고할 만한 GitHub 저장소 12개를 역할별로 재구성했다.
- [[sources/2026-04-02-claude-code-ai-marketing-team-agents-skills]] - Grace Leung의 영상을 바탕으로, Claude Code 안에서 5개 에이전트와 12개 스킬로 AI 마케팅 팀을 설계하는 방법을 정리합니다. 반복 업무를 skill로 분해하고, agent 라우팅과 CLAUDE.md 규칙, Notion 작업 보드, 모바일 원격 제어까지 하나의 운영 루프로 연결하는 흐름을 살펴봅니다.
- [[sources/2026-04-01-mcp-vs-skills-cli-cost-governance]] - MCP의 토큰 비용 함정을 피하고, CLI와 Skills를 결합하여 개발자 도구의 효율성과 거버넌스를 동시에 확보하는 전략을 살펴봅니다.
- [[sources/2026-04-01-claude-howto-complete-guide]] - GitHub 스타 5,900개를 돌파한 claude-howto 리포지토리를 분석합니다. 슬래시 커맨드부터 서브에이전트, MCP, 훅, 플러그인까지 10개 모듈로 구성된 체계적인 Claude Code 학습 경로를 소개합니다.
- [[sources/2026-03-24-gstack-why-it-spread-fast]] - 2026-03-19에 올라온 오늘코드 영상을 바탕으로, gstack가 왜 빠르게 주목받았는지와 browse/runtime 설계가 어떤 trade-off 위에서 만들어졌는지 정리합니다.
- [[sources/2026-03-23-impeccable-design-language-ai-harnesses]] - pbakaus/impeccable 저장소와 공식 사이트를 바탕으로, Impeccable이 Anthropic의 frontend-design를 어떻게 확장하고, 왜 여러 AI 하네스에 맞춘 디자인 운영 레이어로 읽어야 하는지 정리합니다.
- [[sources/2026-03-23-gstack-claude-code-skills]] - 오늘코드 영상과 garrytan/gstack 공식 문서를 바탕으로, gstack의 역할 기반 워크플로, browse 아키텍처, accessibility ref 시스템, 그리고 실전 적용 포인트를 정리합니다.
- [[sources/2026-03-23-claude-code-skill-creators-patterns]] - AgentOS 영상을 바탕으로, Anthropic 팀이 Claude Code 스킬을 실제로 운영하며 드러난 핵심 패턴을 폴더 구조, 가차스, 점진적 공개, 트리거 description, on-demand hooks 관점에서 정리합니다.
- [[sources/2026-03-18-claude-code-skill-autoresearch]] - 안드레이 카파시의 Autoresearch 개념을 Claude Code 스킬 개선에 적용하여, 사람이 직접 프롬프트를 수정하는 대신 데이터와 지표 기반으로 성능을 자동 최적화하는 워크플로우를 살펴봅니다.
- [[sources/2026-03-16-superpowers-skills-persuasion-science]] - Jesse Vincent의 Superpowers 프레임워크를 통해 살펴보는 에이전트 스킬(Skills)의 본질, 세션 부트스트랩, 그리고 설득 원칙을 활용한 에이전트 제어 전략.
- [[sources/2026-03-16-claude-code-superpowers-guide]] - 하리아빠 영상 내용을 바탕으로 obra/superpowers가 왜 질문-계획-TDD-서브에이전트-리뷰 흐름을 강제하는지, 실제 데모와 운영 팁까지 정리합니다.
- [[sources/2026-03-15-claude-code-skill-auto-trigger]] - Claude Code에서 스킬이 자동으로 발동되도록 설계하는 방법을 다룹니다. 스킬 description 작성법, CLAUDE.md 설정, hooks와의 차이점을 실전 예시와 함께 정리했습니다.
- [[sources/2026-03-15-claude-code-frameworks-gsd-omc-superpowers]] - GSD, oh-my-claudecode, Superpowers를 같은 선에서 비교하면 자주 헷갈립니다. 세 도구의 철학, 아키텍처, 강점, 약점, 그리고 PM-Skills와의 궁합까지 한 번에 정리합니다.
- [[sources/2026-03-15-claude-code-features-skills-guide]] - ProductTalk의 Claude Code 기능 가이드를 바탕으로 Markdown files, slash commands, agents, skills, hooks, plugins의 용도를 정리하고, 최신 공식 문서 기준으로 slash commands가 skills와 어떻게 통합되었는지 함께 설명합니다.
- [[sources/2026-03-14-pm-skills-ko-guide]] - lucas-flatwhite/pm-skills-ko 저장소를 기준으로, 8개 플러그인과 65개 스킬, 36개 워크플로가 어떻게 한국어 번역과 검증 스크립트까지 포함한 PM용 AI 마켓플레이스로 구성되는지 정리합니다.
- [[sources/2026-03-12-pm-skills-marketplace]] - Claude Code와 Cowork를 위한 100개 이상의 PM 스킬, 커맨드, 플러그인 - 발견부터 전략, 실행, 출시, 성장까지
- [[sources/2026-03-08-ui-ux-pro-max-skill]] - UI UX Pro Max Skill은 AI 어시스턴트를 위한 디자인 인텔리전스 스킬로, 100개의 산업별 추론 규칙, 67개 UI 스타일, 96개 색상 팔레트를 통해 완벽한 디자인 시스템을 자동으로 생성합니다.
- [[sources/2026-03-05-ai-skills-9-essential]] - AI를 쓴다고 다 빨라지지 않습니다. 같은 AI를 쓰는데 10분에 끝내는 사람과 2시간 삽질하는 사람의 차이는 무엇일까요? AI와 효과적으로 일하는 9가지 필수 스킬을 정리합니다.
- [[sources/2026-02-21-anthropic-skills-complete-guide]] - The Complete Guide to Building Skills for Claude(PDF) 전 장(Introduction~Reference C)을 한국어로 재구성해, Skill 구조·MCP 연계·테스트·배포·운영 체크리스트까지 한 번에 정리합니다.

## 출처

- `raw/2026-04-05-superpowers-plugin-claude-code-guide.md` - Claude Code Superpowers 플러그인 완전 정복 가이드
- `raw/2026-04-05-best-claude-code-github-repos-2026.md` - 2026년에 주목할 Claude Code GitHub 저장소 12선
- `raw/2026-04-02-claude-code-ai-marketing-team-agents-skills.md` - Claude Code로 AI 마케팅 팀 만들기: Agents와 Skills를 어디까지 분리해야 하나
- `raw/2026-04-01-mcp-vs-skills-cli-cost-governance.md` - MCP를 넘어서: 개발자 도구의 비용과 거버넌스를 위한 Skills + CLI 전략
- `raw/2026-04-01-claude-howto-complete-guide.md` - 주말 만에 Claude Code 마스터하기: claude-howto 완전 분석
- `raw/2026-03-24-gstack-why-it-spread-fast.md` - 왜 gstack는 이렇게 빨리 퍼졌나: Claude Code를 팀처럼 움직이게 만드는 설계
- `raw/2026-03-23-impeccable-design-language-ai-harnesses.md` - Impeccable 분석: AI 하네스에 디자인 언어를 주입하는 1개 스킬과 20개 명령
- `raw/2026-03-23-gstack-claude-code-skills.md` - gstack 분석: Garry Tan의 Claude Code Skills는 어떻게 AI를 가상 엔지니어링 팀으로 바꾸는가
- `raw/2026-03-23-claude-code-skill-creators-patterns.md` - Claude Code 스킬, 만든 사람들은 이렇게 쓴다: Anthropic 내부 운영 패턴 7가지
- `raw/2026-03-18-claude-code-skill-autoresearch.md` - Claude Code 스킬을 직접 고치지 마세요: Autoresearch로 자동화하는 AI 에이전트 성능 개선
- `raw/2026-03-16-superpowers-skills-persuasion-science.md` - Superpowers: 스킬(Skills)이라는 추상화와 설득의 과학
- `raw/2026-03-16-claude-code-superpowers-guide.md` - Claude Code Superpowers 가이드: 질문, 계획, TDD, 서브에이전트를 자동 흐름으로 묶는 법
- `raw/2026-03-15-claude-code-skill-auto-trigger.md` - Claude Code 스킬 자동 발동 가이드
- `raw/2026-03-15-claude-code-frameworks-gsd-omc-superpowers.md` - Claude Code 프레임워크 비교: GSD, oh-my-claudecode, Superpowers 중 무엇을 써야 할까
- `raw/2026-03-15-claude-code-features-skills-guide.md` - Claude Code 기능 가이드: Memory, Slash Commands, Agents, Skills, Hooks, Plugins를 언제 써야 할까
- `raw/2026-03-14-pm-skills-ko-guide.md` - pm-skills-ko 분석: 한국어 PM 스킬 마켓플레이스를 실제로 쓰기 좋은 구조로 옮긴 방식
- `raw/2026-03-12-pm-skills-marketplace.md` - PM Skills Marketplace: Claude를 위한 100+ 제품 관리 스킬 모음
- `raw/2026-03-08-ui-ux-pro-max-skill.md` - UI UX Pro Max Skill: AI 기반 디자인 시스템 생성 도구 완벽 가이드
- `raw/2026-03-05-ai-skills-9-essential.md` - AI 스킬 9가지: 이것만 알면 내년에 도태되지 않습니다
- `raw/2026-02-21-anthropic-skills-complete-guide.md` - Anthropic Skill 가이드 전체 재구성: 설계, 테스트, 배포, 트러블슈팅까지
