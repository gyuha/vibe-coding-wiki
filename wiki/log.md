# Wiki Log

> 이 파일은 LLM이 자동으로 유지합니다. 최신 항목이 상단에 추가됩니다.
> 파싱 팁: `grep "^## \[" log.md | head -5` 로 최근 5개 항목을 확인할 수 있습니다.

---

## [2026-04-07] query | GSD 워크플로우 설명

- 참조 페이지: [wiki/sources/2026-03-13-get-shit-done-spec-driven-development-system.md, wiki/sources/2026-03-15-claude-code-frameworks-gsd-omc-superpowers.md, wiki/sources/2026-04-02-claude-code-three-frameworks-gsd-gstack-superpowers.md, wiki/concepts/claude-code-frameworks.md, wiki/concepts/automation-workflows.md]
- 검색 방식: qmd query (하이브리드) + qmd search 보완
- 결과: GSD를 프로젝트 초기화 → 위상 논의 → 위상 계획 → 위상 실행 → 작업 검증 → 마일스톤 완료/다음 마일스톤으로 이어지는 spec-driven 루프로 정리하고, 이 구조가 컨텍스트 로트 방지와 장기 프로젝트 통제를 위해 설계됐음을 설명함.

## [2026-04-07] ingest | raw/ 전체 일괄 반영 (64개 신규 소스)

- 소스: raw/*.md 중 미반영 64개 파일 일괄 처리
- 생성/수정 페이지: [wiki/sources/*.md 66개, wiki/entities/*.md 10개, wiki/concepts/*.md 23개, wiki/index.md, wiki/log.md]
- 주요 업데이트: 남아 있던 raw 소스를 전부 source 페이지로 반영하고, MCP·Skills·Hooks·RAG·Vibe Coding·Frameworks·NotebookLM·GStack 등 반복 주제를 허브 페이지로 추가해 교차 참조 구조를 확장함.

## [2026-04-07] ingest | 유출된 Claude Code 소스에서 읽은 7가지 프롬프트 원칙

- 소스: raw/2026-04-07-claude-code-leak-7-prompt-principles.md
- 생성/수정 페이지: [wiki/sources/2026-04-07-claude-code-leak-7-prompt-principles.md, wiki/concepts/agent-runtime.md, wiki/concepts/prompt-constraints.md, wiki/concepts/verification-gate.md, wiki/concepts/context-budgeting.md, wiki/entities/claude-code.md, wiki/concepts/harness-design.md, wiki/index.md, wiki/log.md]
- 주요 업데이트: Claude Code를 에이전트 런타임으로 보는 관점과 프롬프트 제약, 검증 게이트, 컨텍스트 예산 관리 원칙을 위키 개념 구조로 추가하고 기존 하네스 설명과 연결함.

## [2026-04-07] ingest | Claude Code로 유튜브 영상 100% 자동화하기

- 소스: raw/2026-04-07-claude-code-video-automation.md
- 생성/수정 페이지: [wiki/sources/2026-04-07-claude-code-video-automation.md, wiki/entities/claude-code.md, wiki/entities/capcut.md, wiki/entities/elevenlabs.md, wiki/concepts/agent-orchestration.md, wiki/concepts/video-automation-pipeline.md, wiki/concepts/harness-design.md, wiki/index.md, wiki/log.md]
- 주요 업데이트: Claude Code 기반 영상 자동화 사례를 요약하고, 오케스트레이션, 영상 제작 파이프라인, 하네스 설계 개념과 주요 도구 엔티티를 교차 참조 구조로 추가함.

## [2026-04-07] init | 위키 초기화

- 프로젝트 구조 생성: `raw/`, `raw/assets/`, `wiki/`
- 스키마 파일 생성: `CLAUDE.md`
- 초기 파일 생성: `wiki/index.md`, `wiki/log.md`
- 기반: Andrej Karpathy의 LLM Wiki 패턴 (https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
