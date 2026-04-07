---
title: Model Context Protocol
type: concept
tags: [mcp, protocol, tooling]
sources: [2026-04-06-claude-tradingview-mcp.md, 2026-04-01-mcp-vs-skills-cli-cost-governance.md, 2026-03-28-claude-code-5-open-source-repos.md, 2026-03-05-claude-code-notebooklm-mcp-research-pipeline.md, 2026-03-05-claude-code-complete-guide.md, 2026-03-04-mcp-9-practical-guide-2026.md, 2026-02-21-anthropic-skills-complete-guide.md, 2026-02-18-claude-code-tips-korean-translation.md]
updated: 2026-04-07
---

# Model Context Protocol

Model Context Protocol은 모델이 외부 도구와 데이터를 표준화된 인터페이스로 연결받게 만드는 프로토콜이다.

## 내용

이 위키의 MCP 관련 소스들은 이를 AI 세계의 공통 포트처럼 설명한다. 공식 문서 조회, 브라우저 자동화, IDE/LSP, NotebookLM, TradingView 같은 외부 시스템을 모델이 직접 연결할 수 있게 만든다는 점이 핵심이다.
동시에 모든 문제를 MCP로 풀 필요는 없다는 관점도 반복된다. CLI가 더 간단한 경우, 토큰 비용이 더 큰 경우, 읽기 전용이 안전한 경우처럼 운영 원칙과 거버넌스 문제까지 함께 다룬다.

현재 위키에서는 8개 소스가 이 주제를 다룬다. 대표적으로 Claude를 TradingView에 연결하면 무엇이 달라질까: TradingView MCP 구조 정리, MCP를 넘어서: 개발자 도구의 비용과 거버넌스를 위한 Skills + CLI 전략, Claude Code를 압도적으로 강하게 만드는 오픈소스 리포지토리 5개 (2026년 3월) 등이 있다.

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/context-engineering]] - 무엇을 얼마나 어떤 형식으로 보여 줄지 설계하는 작업이다.
- [[concepts/context-budgeting]] - 턴 비용, 스킬 설명 길이, 로그 오염 같은 예산 문제를 다룬다.
- [[concepts/skills]] - 반복 작업을 재사용 가능한 운영 규칙으로 묶는 단위다.
- [[concepts/automation-workflows]] - 수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.

## 등장 소스

- [[sources/2026-04-06-claude-tradingview-mcp]] - Lewis Jackson의 영상을 바탕으로, Claude Code와 TradingView MCP를 연결해 차트 이미지를 보내는 대신 실시간 코드·값 기반으로 차트를 조작하고 rules.json, Pine Script, morning brief까지 이어지는 흐름을 정리합니다.
- [[sources/2026-04-01-mcp-vs-skills-cli-cost-governance]] - MCP의 토큰 비용 함정을 피하고, CLI와 Skills를 결합하여 개발자 도구의 효율성과 거버넌스를 동시에 확보하는 전략을 살펴봅니다.
- [[sources/2026-03-28-claude-code-5-open-source-repos]] - Auto Research(Karpathy), OpenSpace, CLI Anything, Claude Peers, Google Workspace CLI — 2026년 3월에 등장한 Claude Code 생태계의 게임체인저 오픈소스 5개를 심층 분석합니다.
- [[sources/2026-03-05-claude-code-notebooklm-mcp-research-pipeline]] - qjc.ai의 Threads 연속 포스트를 바탕으로, Claude Code와 NotebookLM을 MCP로 연결해 리서치-분석-콘텐츠 생성을 한 줄 명령으로 자동화하는 구조를 정리합니다.
- [[sources/2026-03-05-claude-code-complete-guide]] - Claude Code 2026 에디션 - 바이브 코딩의 기본 개념부터 Agent Teams, Hooks, MCP 서버, 보안 체크리스트까지 28개 섹션에 걸친 완벽 가이드
- [[sources/2026-03-04-mcp-9-practical-guide-2026]] - 전 스타트업 CTO가 실무에서 10개월간 사용한 MCP 9개를 필수/선택/주의로 분류하고, 각각의 장단점과 대안을 타임스탬프 근거와 함께 정리합니다.
- [[sources/2026-02-21-anthropic-skills-complete-guide]] - The Complete Guide to Building Skills for Claude(PDF) 전 장(Introduction~Reference C)을 한국어로 재구성해, Skill 구조·MCP 연계·테스트·배포·운영 체크리스트까지 한 번에 정리합니다.
- [[sources/2026-02-18-claude-code-tips-korean-translation]] - GitHub 저장소 ykdojo/claude-code-tips의 핵심 팁을 한국어로 번역하고, 실무 적용 기준으로 다시 구조화한 요약 가이드입니다.

## 출처

- `raw/2026-04-06-claude-tradingview-mcp.md` - Claude를 TradingView에 연결하면 무엇이 달라질까: TradingView MCP 구조 정리
- `raw/2026-04-01-mcp-vs-skills-cli-cost-governance.md` - MCP를 넘어서: 개발자 도구의 비용과 거버넌스를 위한 Skills + CLI 전략
- `raw/2026-03-28-claude-code-5-open-source-repos.md` - Claude Code를 압도적으로 강하게 만드는 오픈소스 리포지토리 5개 (2026년 3월)
- `raw/2026-03-05-claude-code-notebooklm-mcp-research-pipeline.md` - Claude Code에서 /research 한 번으로 끝내기: NotebookLM MCP 리서치 파이프라인 정리
- `raw/2026-03-05-claude-code-complete-guide.md` - Claude Code 완전 가이드: 바이브 코딩에서 에이전틱 엔지니어링까지
- `raw/2026-03-04-mcp-9-practical-guide-2026.md` - 실무에서 10개월 써본 MCP 9개 정리: 2026년 필수 vs 대체 가능 vs 주의 필요
- `raw/2026-02-21-anthropic-skills-complete-guide.md` - Anthropic Skill 가이드 전체 재구성: 설계, 테스트, 배포, 트러블슈팅까지
- `raw/2026-02-18-claude-code-tips-korean-translation.md` - ykdojo/claude-code-tips 한글 번역·정리: 45개 팁(0~45) 실무 요약
