---
title: Automation Workflows
type: concept
tags: [automation, workflow, pipelines]
sources: [2026-04-07-claude-code-video-automation.md, 2026-04-07-claude-code-codex-entry-path.md, 2026-04-06-karpathy-llm-wiki.md, 2026-04-06-claude-tradingview-mcp.md, 2026-04-05-superpowers-plugin-claude-code-guide.md, 2026-04-05-design-md-ai-agent-design-system.md, 2026-04-04-claude-code-cli-tools-10-picks.md, 2026-04-02-gstack-vs-harness-engineering-practical-view.md, 2026-04-02-claude-code-three-frameworks-gsd-gstack-superpowers.md, 2026-04-02-claude-code-notebooklm-infinite-memory.md, 2026-04-01-mcp-vs-skills-cli-cost-governance.md, 2026-04-01-claude-code-source-code-9-secrets.md, 2026-03-30-harness-engineering-practice-management.md, 2026-03-30-harness-engineering-beginner-guide.md, 2026-03-30-game-design-planning-core-fun-intent.md, 2026-03-30-claude-code-14-slash-commands.md, 2026-03-29-openai-codex-use-cases.md, 2026-03-23-gstack-claude-code-skills.md, 2026-03-23-claude-code-skill-creators-patterns.md, 2026-03-18-remotion-codex-ai-video-workflow.md, 2026-03-18-gemini-gems-work-automation-guide.md, 2026-03-18-claude-code-skill-autoresearch.md, 2026-03-18-agents-md-site-open-standard-guide.md, 2026-03-17-git-worktree-multi-agent-development-environment.md, 2026-03-15-claude-ralph-loop-plugin.md, 2026-03-14-pm-skills-ko-guide.md, 2026-03-13-paperclip-ai-orchestration.md, 2026-03-13-magic-light-ai-animation-tool.md, 2026-03-13-get-shit-done-spec-driven-development-system.md, 2026-03-12-pm-skills-marketplace.md, 2026-03-08-ui-ux-pro-max-skill.md, 2026-03-05-toss-harness-team-productivity.md, 2026-03-05-claude-code-hooks.md, 2026-03-05-ai-skills-9-essential.md]
updated: 2026-04-07
---

# Automation Workflows

Automation workflows는 조사, 생성, 검증, 배포, 업로드 같은 단계를 파이프라인으로 묶어 수작업을 줄이는 설계 방식이다.

## 내용

이 위키의 많은 소스는 자동화를 단일 모델 호출보다 단계형 오케스트레이션으로 다룬다. 리서치 파이프라인, 영상 제작, 마케팅 팀 운영, 애니메이션 생성, CLI 조합 등 표현은 달라도 공통적으로 단계와 산출물을 분리한다.
이 개념은 [[concepts/agent-orchestration]], [[concepts/harness-design]], [[concepts/video-automation-pipeline]], [[concepts/verification-gate]]와 촘촘히 연결된다.

현재 위키에서는 34개 소스가 이 주제를 다룬다. 대표적으로 Claude Code로 유튜브 영상 100% 자동화하기: 기획부터 CapCut 편집까지, 코딩 입문자는 Claude Code부터 시작하면 막힐까: Codex와 역할을 나누는 법, Karpathy의 LLM Wiki: RAG 대신 누적되는 영속적 위키라는 발상 등이 있다.

## 관련 페이지

- [[concepts/agent-orchestration]] - 여러 역할과 단계를 분리해 조율하는 구조를 다루는 개념이다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[concepts/video-automation-pipeline]] - 영상 기획·생성·편집을 파이프라인으로 나누는 관점이다.
- [[concepts/verification-gate]] - 완료 선언 전에 실행과 확인을 강제하는 품질 게이트다.
- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.

## 등장 소스

- [[sources/2026-04-07-claude-code-video-automation]] - Builder Josh 영상에서 소개된 사례를 바탕으로, Claude Code와 스킬·에이전트·TTS·CapCut JSON 조합으로 기획부터 편집까지 자동화하는 구조를 정리합니다.
- [[sources/2026-04-07-claude-code-codex-entry-path]] - CHOI의 Threads 스레드를 바탕으로, 비개발자 입문자는 왜 Claude Code 같은 CLI 도구보다 바이브 코딩 플랫폼과 Codex를 먼저 경험하는 편이 나은지, 그리고 이후 Claude Code와 Codex를 어떻게 하이브리드로 나눠 쓰는지 정리합니다.
- [[sources/2026-04-06-karpathy-llm-wiki]] - Andrej Karpathy의 LLM Wiki gist와 GeekNews 요약을 바탕으로, raw source와 wiki 사이에 영속적 markdown 지식층을 두는 발상을 RAG와 비교해 정리합니다.
- [[sources/2026-04-06-claude-tradingview-mcp]] - Lewis Jackson의 영상을 바탕으로, Claude Code와 TradingView MCP를 연결해 차트 이미지를 보내는 대신 실시간 코드·값 기반으로 차트를 조작하고 rules.json, Pine Script, morning brief까지 이어지는 흐름을 정리합니다.
- [[sources/2026-04-05-superpowers-plugin-claude-code-guide]] - Claude Code의 Superpowers 플러그인을 깊이 파헤칩니다. 브레인스토밍부터 TDD, 코드 리뷰, 비주얼 컴패니언까지 14개 스킬과 7단계 워크플로우를 완전히 이해하고 실무에 적용하는 방법을 안내합니다.
- [[sources/2026-04-05-design-md-ai-agent-design-system]] - Google Stitch가 도입한 DESIGN.md 개념과 55개 이상의 실제 사이트 디자인 시스템을 담은 awesome-design-md 컬렉션을 소개합니다. AI 에이전트가 일관된 UI를 생성하도록 돕는 플레인텍스트 디자인 명세의 구조와 활용법을 정리합니다.
- [[sources/2026-04-04-claude-code-cli-tools-10-picks]] - Chase AI의 영상을 바탕으로, Claude Code에서 생산성을 높여 주는 10가지 CLI 도구를 역할별로 정리합니다. 연구, 배포, 백엔드, 브라우저 자동화, 로컬 모델 선택, Google Workspace 통합까지 왜 CLI가 MCP보다 더 직접적인 선택이 될 수 있는지도 함께 살펴봅니다.
- [[sources/2026-04-02-gstack-vs-harness-engineering-practical-view]] - Jay Choi의 영상을 바탕으로, GStack과 Harness Engineering을 유행하는 AI 코딩 용어가 아니라 실제 문제를 푸는 설계 방식으로 해석합니다. 역할 분리, 컨텍스트 관리, 자기 평가 한계, 프로젝트 규칙 전달 문제를 어떻게 다루는지 정리합니다.
- [[sources/2026-04-02-claude-code-three-frameworks-gsd-gstack-superpowers]] - Eric Tech의 영상을 바탕으로, Claude Code 정확도를 높이기 위해 커뮤니티가 만든 세 가지 프레임워크 GSD, GStack, Superpowers를 비교합니다. 각각이 프로세스, 컨텍스트, 관점 중 무엇을 제약하는지와 함께 조합해서 쓰는 방법까지 정리합니다.
- [[sources/2026-04-02-claude-code-notebooklm-infinite-memory]] - Jack Roberts의 영상을 바탕으로, Claude Code와 NotebookLM을 연결해 세션 요약을 장기 기억처럼 재사용하고 토큰 비용을 줄이는 워크플로우를 정리합니다. unofficial skill 연결, enrichment, asset generation, wrap-up memory 저장 전략까지 단계별로 살펴봅니다.
- [[sources/2026-04-01-mcp-vs-skills-cli-cost-governance]] - MCP의 토큰 비용 함정을 피하고, CLI와 Skills를 결합하여 개발자 도구의 효율성과 거버넌스를 동시에 확보하는 전략을 살펴봅니다.
- [[sources/2026-04-01-claude-code-source-code-9-secrets]] - 누군가 유출된 Claude Code 소스코드 51만 줄을 뜯어봤습니다. 대부분의 사람이 모르고 지나치는 9가지를 정리했어요. 페라리를 1단 기어로만 몰고 있었다면, 이제 기어를 올릴 때입니다.
- [[sources/2026-03-30-harness-engineering-practice-management]] - 하네스 엔지니어링의 4가지 구성 요소(헌법·작업 구조·검증·실행 루프), 레포지토리 vs 애플리케이션 하네스 차이, 사주팔자 앱 실전 따라하기, 그리고 피터 드러커 MBO와 연결되는 경영학적 본질까지 한 편에 정리한다.
- [[sources/2026-03-30-harness-engineering-beginner-guide]] - 하네스 엔지니어링이 왜 생겼고 무엇인지, 말 하네스 비유부터 컨텍스트 엔지니어링 → MCP → 스킬 → 하네스의 진화 과정과 워크데스크 비유까지 초보자 눈높이로 정리한다.
- [[sources/2026-03-30-game-design-planning-core-fun-intent]] - 게임 기획서가 타인에게 쓰레기로 느껴지는 구조적 이유를 분석하고, '취향 노트 → 영감 → 핵심 의도 → 테스트' 사이클을 통해 재밌는 게임을 기획하는 방법을 정리한다.
- [[sources/2026-03-30-claude-code-14-slash-commands]] - Claude Code에 숨어 있는 슬래시 명령어 14개 모음. /compact, /resume, /effort 등 실무에서 바로 써먹을 수 있는 컨텍스트 절약·세션 복구·비용 관리 명령어를 한눈에 정리했다.
- [[sources/2026-03-29-openai-codex-use-cases]] - OpenAI가 공개한 Codex 공식 활용 사례 12가지를 Engineering·Front-end·Data·Integrations·Mobile·Evaluation 6개 카테고리로 정리. 스타터 프롬프트, 권장 Skills, 난이도까지 한눈에 파악.
- [[sources/2026-03-23-gstack-claude-code-skills]] - 오늘코드 영상과 garrytan/gstack 공식 문서를 바탕으로, gstack의 역할 기반 워크플로, browse 아키텍처, accessibility ref 시스템, 그리고 실전 적용 포인트를 정리합니다.
- [[sources/2026-03-23-claude-code-skill-creators-patterns]] - AgentOS 영상을 바탕으로, Anthropic 팀이 Claude Code 스킬을 실제로 운영하며 드러난 핵심 패턴을 폴더 구조, 가차스, 점진적 공개, 트리거 description, on-demand hooks 관점에서 정리합니다.
- [[sources/2026-03-18-remotion-codex-ai-video-workflow]] - Alex AI 영상(https://www.youtube.com/watch?v=cSWpNjXeahE)을 바탕으로 Remotion, Codex, 이미지/GIF 레이어를 조합해 더 자연스러운 AI 영상을 만드는 흐름을 정리합니다.
- [[sources/2026-03-18-gemini-gems-work-automation-guide]] - 유튜브 영상과 Google 공식 문서를 함께 보며 Gemini Gems를 반복 프롬프트 저장소가 아니라 재사용 가능한 업무 자동화 단위로 쓰는 방법, 그리고 영상에서 말한 '슈퍼잼스'를 정확히 해석하는 법을 정리합니다.
- [[sources/2026-03-18-claude-code-skill-autoresearch]] - 안드레이 카파시의 Autoresearch 개념을 Claude Code 스킬 개선에 적용하여, 사람이 직접 프롬프트를 수정하는 대신 데이터와 지표 기반으로 성능을 자동 최적화하는 워크플로우를 살펴봅니다.
- [[sources/2026-03-18-agents-md-site-open-standard-guide]] - agents.md 사이트 본문을 바탕으로, AGENTS.md가 왜 README와 분리된 오픈 포맷으로 제안되는지와 여러 코딩 에이전트 사이에서 어떻게 공통 규칙 파일로 작동하는지 정리합니다.
- [[sources/2026-03-17-git-worktree-multi-agent-development-environment]] - Git 공식 문서와 KKamJi 글을 바탕으로, git worktree를 실제로 언제 어떻게 쓰는지 예제 중심으로 정리합니다. 새 브랜치 작업, 긴급 hotfix, 병렬 멀티 에이전트 운영, 정리와 복구까지 한 흐름으로 다룹니다.
- [[sources/2026-03-15-claude-ralph-loop-plugin]] - Claude가 작업을 완료했다고 보고해도 실제로는 테스트 실패나 린트 에러가 발생하는 경우가 많습니다. Ralph Loop를 사용하면 Claude가 스스로 검증하고 수정하며 완벽하게 작업을 완료할 때까지 반복합니다. Docker 샌드박스, PRD 생성, 태스크 관리까지 지원하는 완전한 자동화 솔루션을 소개합니다.
- [[sources/2026-03-14-pm-skills-ko-guide]] - lucas-flatwhite/pm-skills-ko 저장소를 기준으로, 8개 플러그인과 65개 스킬, 36개 워크플로가 어떻게 한국어 번역과 검증 스크립트까지 포함한 PM용 AI 마켓플레이스로 구성되는지 정리합니다.
- [[sources/2026-03-13-paperclip-ai-orchestration]] - Paperclip은 AI 에이전트로 구성된 조직을 관리하는 오픈소스 오케스트레이션 플랫폼입니다. 조직도, 목표 추적, 비용 관리, 거버넌스를 통합하여 자율 회사를 구축할 수 있습니다.
- [[sources/2026-03-13-magic-light-ai-animation-tool]] - 프롬프트 딱 한 줄로 50분짜리 애니메이션을 만들 수 있는 AI 툴 매직 라이트의 핵심 기능과 활용법을 상세히 소개합니다.
- [[sources/2026-03-13-get-shit-done-spec-driven-development-system]] - Claude Code, OpenCode, Gemini CLI, Codex를 위한 가볍고 강력한 메타 프롬프팅 및 컨텍스트 엔지니어링 시스템인 GSD를 소개합니다.
- [[sources/2026-03-12-pm-skills-marketplace]] - Claude Code와 Cowork를 위한 100개 이상의 PM 스킬, 커맨드, 플러그인 - 발견부터 전략, 실행, 출시, 성장까지
- [[sources/2026-03-08-ui-ux-pro-max-skill]] - UI UX Pro Max Skill은 AI 어시스턴트를 위한 디자인 인텔리전스 스킬로, 100개의 산업별 추론 규칙, 67개 UI 스타일, 96개 색상 팔레트를 통해 완벽한 디자인 시스템을 자동으로 생성합니다.
- [[sources/2026-03-05-toss-harness-team-productivity]] - 토스페이먼츠의 'Harness' 개념을 통해 LLM 팀의 생산성 저점을 높이는 방법을 살펴봅니다. 컨텍스트 엔지니어링의 중요성과 실행 가능한 SSOT, 그리고 세 가지 지식 계층 아키텍처를 소개합니다.
- [[sources/2026-03-05-claude-code-hooks]] - Claude Code Hooks의 이벤트 라이프사이클, 설정 스키마, matcher, 종료 코드와 JSON 결정 제어, prompt/agent/HTTP/async 훅의 제약과 실전 패턴을 공식 문서 근거로 정리합니다.
- [[sources/2026-03-05-ai-skills-9-essential]] - AI를 쓴다고 다 빨라지지 않습니다. 같은 AI를 쓰는데 10분에 끝내는 사람과 2시간 삽질하는 사람의 차이는 무엇일까요? AI와 효과적으로 일하는 9가지 필수 스킬을 정리합니다.

## 출처

- `raw/2026-04-07-claude-code-video-automation.md` - Claude Code로 유튜브 영상 100% 자동화하기: 기획부터 CapCut 편집까지
- `raw/2026-04-07-claude-code-codex-entry-path.md` - 코딩 입문자는 Claude Code부터 시작하면 막힐까: Codex와 역할을 나누는 법
- `raw/2026-04-06-karpathy-llm-wiki.md` - Karpathy의 LLM Wiki: RAG 대신 누적되는 영속적 위키라는 발상
- `raw/2026-04-06-claude-tradingview-mcp.md` - Claude를 TradingView에 연결하면 무엇이 달라질까: TradingView MCP 구조 정리
- `raw/2026-04-05-superpowers-plugin-claude-code-guide.md` - Claude Code Superpowers 플러그인 완전 정복 가이드
- `raw/2026-04-05-design-md-ai-agent-design-system.md` - DESIGN.md: AI 에이전트를 위한 디자인 시스템 명세 파일
- `raw/2026-04-04-claude-code-cli-tools-10-picks.md` - Claude Code를 더 강하게 만드는 CLI 도구 10선: MCP보다 CLI가 잘 맞는 순간들
- `raw/2026-04-02-gstack-vs-harness-engineering-practical-view.md` - GStack과 Harness Engineering, 진짜 중요한 건 이름이 아니라 문제 설정이다
- `raw/2026-04-02-claude-code-three-frameworks-gsd-gstack-superpowers.md` - Claude Code 정확도를 높이는 세 가지 프레임워크: GSD, GStack, Superpowers를 어떻게 함께 볼까
- `raw/2026-04-02-claude-code-notebooklm-infinite-memory.md` - Claude Code + NotebookLM으로 무한 메모리 만들기: 세션 기억, 비용, RAG를 한 번에 묶는 방법
- `raw/2026-04-01-mcp-vs-skills-cli-cost-governance.md` - MCP를 넘어서: 개발자 도구의 비용과 거버넌스를 위한 Skills + CLI 전략
- `raw/2026-04-01-claude-code-source-code-9-secrets.md` - 유출된 Claude Code 소스코드 51만 줄에서 발견한 9가지 비밀
- `raw/2026-03-30-harness-engineering-practice-management.md` - 하네스 엔지니어링 따라하기: AI에게 일 잘 시키는 환경 설계법
- `raw/2026-03-30-harness-engineering-beginner-guide.md` - 초보자도 이해하는 하네스 엔지니어링: 에이전트를 말처럼 다루는 법
- `raw/2026-03-30-game-design-planning-core-fun-intent.md` - 당신의 게임 기획서가 쓰레기인 이유 — 취향과 의도 중심의 게임 기획론
- `raw/2026-03-30-claude-code-14-slash-commands.md` - 몰라서 못 쓰는 Claude Code 개꿀 슬래시 명령어 14개
- `raw/2026-03-29-openai-codex-use-cases.md` - OpenAI Codex 공식 활용 사례 12가지: 실무 적용 가이드
- `raw/2026-03-23-gstack-claude-code-skills.md` - gstack 분석: Garry Tan의 Claude Code Skills는 어떻게 AI를 가상 엔지니어링 팀으로 바꾸는가
- `raw/2026-03-23-claude-code-skill-creators-patterns.md` - Claude Code 스킬, 만든 사람들은 이렇게 쓴다: Anthropic 내부 운영 패턴 7가지
- `raw/2026-03-18-remotion-codex-ai-video-workflow.md` - 코덱스와 리모션으로 PPT 느낌 없이 감각적인 AI 영상을 만드는 실전 워크플로우
- `raw/2026-03-18-gemini-gems-work-automation-guide.md` - Gemini Gems 실전 가이드: 반복 프롬프트를 나만의 AI 업무 자동화 도구로 바꾸는 법
- `raw/2026-03-18-claude-code-skill-autoresearch.md` - Claude Code 스킬을 직접 고치지 마세요: Autoresearch로 자동화하는 AI 에이전트 성능 개선
- `raw/2026-03-18-agents-md-site-open-standard-guide.md` - agents.md 사이트가 보여 준 AGENTS.md의 실제 쓰임새: 왜 '에이전트용 README'가 표준 언어가 됐는가
- `raw/2026-03-17-git-worktree-multi-agent-development-environment.md` - Git Worktree 예제로 익히기: 새 작업, 긴급 hotfix, 병렬 작업까지 한 번에
- `raw/2026-03-15-claude-ralph-loop-plugin.md` - Claude가 알아서 완벽하게 일 처리하게 만드는 법 - Ralph Loop
- `raw/2026-03-14-pm-skills-ko-guide.md` - pm-skills-ko 분석: 한국어 PM 스킬 마켓플레이스를 실제로 쓰기 좋은 구조로 옮긴 방식
- `raw/2026-03-13-paperclip-ai-orchestration.md` - Paperclip: AI 직원으로 구동되는 자율 회사 오픈소스 오케스트레이션
- `raw/2026-03-13-magic-light-ai-animation-tool.md` - 프롬프트 한 줄로 50분 AI 애니메이션 뽑는 매직 라이트 완전 정복
- `raw/2026-03-13-get-shit-done-spec-driven-development-system.md` - GSD - AI 코드 개발을 위한 컨텍스트 엔지니어링 및 스펙 기반 개발 시스템
- `raw/2026-03-12-pm-skills-marketplace.md` - PM Skills Marketplace: Claude를 위한 100+ 제품 관리 스킬 모음
- `raw/2026-03-08-ui-ux-pro-max-skill.md` - UI UX Pro Max Skill: AI 기반 디자인 시스템 생성 도구 완벽 가이드
- `raw/2026-03-05-toss-harness-team-productivity.md` - Software 3.0 시대, Harness를 통한 조직 생산성 저점 높이기
- `raw/2026-03-05-claude-code-hooks.md` - Claude Code Hooks 완전 정복: 이벤트/결정 제어/비동기까지 한 번에 이해하기
- `raw/2026-03-05-ai-skills-9-essential.md` - AI 스킬 9가지: 이것만 알면 내년에 도태되지 않습니다
