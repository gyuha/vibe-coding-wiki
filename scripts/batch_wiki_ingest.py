#!/usr/bin/env python3

from __future__ import annotations

import re
from collections import defaultdict
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "raw"
WIKI_DIR = ROOT / "wiki"
SOURCES_DIR = WIKI_DIR / "sources"
ENTITIES_DIR = WIKI_DIR / "entities"
CONCEPTS_DIR = WIKI_DIR / "concepts"
ANALYSES_DIR = WIKI_DIR / "analyses"
INDEX_PATH = WIKI_DIR / "index.md"
LOG_PATH = WIKI_DIR / "log.md"
TODAY = date.today().isoformat()


EXISTING_PAGE_CATALOG = {
    "entities/claude-code": {
        "title": "Claude Code",
        "note": "이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.",
    },
    "entities/capcut": {
        "title": "CapCut",
        "note": "영상 자동화와 편집 명세 생성 문맥에서 함께 읽을 수 있는 도구다.",
    },
    "entities/elevenlabs": {
        "title": "ElevenLabs",
        "note": "TTS와 자막 생성 문맥에서 연결되는 음성 도구다.",
    },
    "concepts/agent-runtime": {
        "title": "Agent Runtime",
        "note": "도구 선택과 실행 결과 반영 루프 관점에서 연결되는 개념이다.",
    },
    "concepts/agent-orchestration": {
        "title": "Agent Orchestration",
        "note": "여러 역할과 단계를 분리해 조율하는 구조를 다루는 개념이다.",
    },
    "concepts/video-automation-pipeline": {
        "title": "Video Automation Pipeline",
        "note": "영상 기획·생성·편집을 파이프라인으로 나누는 관점이다.",
    },
    "concepts/harness-design": {
        "title": "Harness Design",
        "note": "작업 규칙과 산출물 구조를 설계하는 상위 개념이다.",
    },
    "concepts/prompt-constraints": {
        "title": "Prompt Constraints",
        "note": "행동 범위를 좁히는 프롬프트 설계 원칙과 연결된다.",
    },
    "concepts/verification-gate": {
        "title": "Verification Gate",
        "note": "완료 선언 전에 실행과 확인을 강제하는 품질 게이트다.",
    },
    "concepts/context-budgeting": {
        "title": "Context Budgeting",
        "note": "턴 비용, 스킬 설명 길이, 로그 오염 같은 예산 문제를 다룬다.",
    },
}


GENERATED_HUBS = {
    "entities/anthropic": {
        "type": "entity",
        "title": "Anthropic",
        "tags": ["organization", "claude", "agentic-coding"],
        "summary": "Anthropic은 Claude와 Claude Code를 만드는 조직으로, 이 위키에서는 agentic coding 운영 원칙의 배경으로 반복 등장한다.",
        "body": [
            "이 위키의 여러 소스는 Anthropic을 단순 모델 공급자가 아니라 에이전트 런타임과 운영 규칙을 제안하는 플레이어로 다룬다. 특히 Skills, Hooks, Agentic Coding Trends, 내부 프롬프트 원칙 같은 문맥에서 반복해서 참조된다.",
            "Anthropic 관련 문서들은 보통 모델 성능 자체보다 일 시키는 방식, 도구 연결, 검증, 팀 생산성 설계를 함께 다룬다. 따라서 이 엔티티는 [[entities/claude-code]], [[concepts/skills]], [[concepts/hooks]], [[concepts/harness-design]]과 강하게 연결된다.",
        ],
        "related": [
            "entities/claude-code",
            "concepts/skills",
            "concepts/hooks",
            "concepts/harness-design",
            "concepts/agent-runtime",
        ],
        "note": "Claude 생태계와 운영 원칙의 배경 조직이다.",
    },
    "entities/notebooklm": {
        "type": "entity",
        "title": "NotebookLM",
        "tags": ["product", "research", "memory"],
        "summary": "NotebookLM은 Claude Code와 연결될 때 장기 메모리, 리서치 수집, RAG형 지식 재사용을 돕는 외부 연구 도구로 등장한다.",
        "body": [
            "NotebookLM 관련 소스들은 보통 세션 밖 지식을 다시 가져오는 연구 보조 계층으로 이를 해석한다. YouTube 수집, 리서치 파이프라인, 세션 기억 재사용, 비용 절감 같은 목적이 중심이다.",
            "이 엔티티는 [[concepts/mcp]], [[concepts/rag]], [[concepts/context-budgeting]]과 함께 읽을 때 의미가 더 분명해진다. Claude Code와 직접 결합되는 사례가 많기 때문에 [[entities/claude-code]]와도 밀접하다.",
        ],
        "related": [
            "entities/claude-code",
            "concepts/mcp",
            "concepts/rag",
            "concepts/context-budgeting",
            "concepts/automation-workflows",
        ],
        "note": "장기 기억과 리서치 자동화 문맥의 외부 연구 도구다.",
    },
    "entities/superpowers": {
        "type": "entity",
        "title": "Superpowers",
        "tags": ["framework", "skills", "workflow"],
        "summary": "Superpowers는 Claude Code 위에 스킬과 워크플로우 레이어를 얹는 대표적인 커뮤니티 프레임워크다.",
        "body": [
            "이 위키에서 Superpowers는 단순 플러그인보다 작업 절차를 표준화하는 운영 레이어로 읽힌다. 브레인스토밍, 계획, TDD, 코드 리뷰, 시각 보조 같은 스킬 묶음이 핵심이다.",
            "Superpowers 관련 문서는 스킬 description 설계, 세션 부트스트랩, 프레임워크 비교, 플러그인 구조를 함께 다룬다. 따라서 [[concepts/skills]], [[concepts/claude-code-frameworks]], [[concepts/harness-design]]과 함께 보는 편이 좋다.",
        ],
        "related": [
            "entities/claude-code",
            "concepts/skills",
            "concepts/claude-code-frameworks",
            "concepts/harness-design",
            "concepts/prompt-constraints",
        ],
        "note": "스킬 기반 운영 레이어를 대표하는 프레임워크다.",
    },
    "entities/gstack": {
        "type": "entity",
        "title": "GStack",
        "tags": ["framework", "agents", "runtime"],
        "summary": "GStack은 Claude Code를 팀처럼 움직이게 만드는 다중 에이전트 프레임워크로 자주 비교 대상에 오른다.",
        "body": [
            "GStack 관련 문서는 역할 분리, browse/runtime 분리, 컨텍스트 관리, 자기 평가 한계 같은 문제를 해결하려는 설계로 이를 설명한다. 이름 자체보다 어떤 문제를 풀도록 설계됐는지가 더 중요하다는 시각이 반복된다.",
            "이 엔티티는 [[concepts/agent-orchestration]], [[concepts/context-budgeting]], [[concepts/claude-code-frameworks]], [[concepts/harness-design]]과 긴밀히 연결된다.",
        ],
        "related": [
            "entities/claude-code",
            "concepts/agent-orchestration",
            "concepts/context-budgeting",
            "concepts/claude-code-frameworks",
            "concepts/harness-design",
        ],
        "note": "멀티 에이전트 팀 운영과 프레임워크 비교 문맥의 핵심 도구다.",
    },
    "entities/openai-codex": {
        "type": "entity",
        "title": "OpenAI Codex",
        "tags": ["product", "coding-agent", "openai"],
        "summary": "OpenAI Codex는 Claude Code와 자주 비교되거나 역할을 분담하는 코딩 에이전트 계열 도구로 등장한다.",
        "body": [
            "Codex 관련 소스는 공식 활용 사례, AI 영상 워크플로우, 입문자 경로 비교 같은 문맥에서 나타난다. 여기서는 도구 경쟁보다 어떤 단계에 어떤 도구가 더 맞는가가 핵심 질문이다.",
            "따라서 이 엔티티는 [[entities/claude-code]], [[concepts/automation-workflows]], [[concepts/vibe-coding]], [[concepts/ai-productivity]]와 함께 읽을 때 의미가 분명해진다.",
        ],
        "related": [
            "entities/claude-code",
            "concepts/automation-workflows",
            "concepts/vibe-coding",
            "concepts/ai-productivity",
            "concepts/claude-code-frameworks",
        ],
        "note": "Claude Code와 비교되거나 역할을 분담하는 코딩 에이전트다.",
    },
    "entities/tradingview": {
        "type": "entity",
        "title": "TradingView",
        "tags": ["product", "charts", "mcp"],
        "summary": "TradingView는 Claude Code가 MCP를 통해 실시간 차트와 규칙 파일을 다루는 외부 분석 도구 사례로 등장한다.",
        "body": [
            "이 위키에서 TradingView는 이미지 스크린샷이 아니라 값과 코드 기반 차트 조작으로 연결되는 예시다. 차트 해석, Pine Script, rules.json, morning brief 같은 실무 흐름이 함께 논의된다.",
            "즉 TradingView는 [[concepts/mcp]]가 실제로 어떤 외부 시스템 연결 가치를 만드는지 보여 주는 대표 사례다. [[entities/claude-code]]와 [[concepts/automation-workflows]]도 함께 연결된다.",
        ],
        "related": [
            "entities/claude-code",
            "concepts/mcp",
            "concepts/automation-workflows",
            "concepts/context-engineering",
            "concepts/harness-design",
        ],
        "note": "MCP 기반 실시간 차트 분석 연결 사례다.",
    },
    "entities/remotion": {
        "type": "entity",
        "title": "Remotion",
        "tags": ["video", "automation", "frontend"],
        "summary": "Remotion은 코드로 영상 장면과 애니메이션을 조립하는 도구로, AI 영상 워크플로우 문맥에서 Codex와 함께 등장한다.",
        "body": [
            "Remotion 관련 소스는 영상 자동화를 단순 프롬프트 생성이 아니라 레이어, 장면, GIF, 코드 기반 모션 설계 문제로 보는 관점을 보여 준다. 그래서 PowerPoint 같은 단조로운 결과를 피하는 실전 워크플로우에 자주 연결된다.",
            "이 엔티티는 [[concepts/video-automation-pipeline]], [[concepts/automation-workflows]], [[entities/openai-codex]]와 함께 읽으면 맥락이 선명해진다.",
        ],
        "related": [
            "concepts/video-automation-pipeline",
            "concepts/automation-workflows",
            "entities/openai-codex",
            "entities/claude-code",
            "concepts/vibe-coding",
        ],
        "note": "코드 기반 영상 제작 워크플로우를 대표하는 도구다.",
    },
    "concepts/mcp": {
        "type": "concept",
        "title": "Model Context Protocol",
        "tags": ["mcp", "protocol", "tooling"],
        "summary": "Model Context Protocol은 모델이 외부 도구와 데이터를 표준화된 인터페이스로 연결받게 만드는 프로토콜이다.",
        "body": [
            "이 위키의 MCP 관련 소스들은 이를 AI 세계의 공통 포트처럼 설명한다. 공식 문서 조회, 브라우저 자동화, IDE/LSP, NotebookLM, TradingView 같은 외부 시스템을 모델이 직접 연결할 수 있게 만든다는 점이 핵심이다.",
            "동시에 모든 문제를 MCP로 풀 필요는 없다는 관점도 반복된다. CLI가 더 간단한 경우, 토큰 비용이 더 큰 경우, 읽기 전용이 안전한 경우처럼 운영 원칙과 거버넌스 문제까지 함께 다룬다.",
        ],
        "related": [
            "entities/claude-code",
            "concepts/context-engineering",
            "concepts/context-budgeting",
            "concepts/skills",
            "concepts/automation-workflows",
        ],
        "note": "외부 시스템을 모델과 연결하는 표준 프로토콜이다.",
    },
    "concepts/skills": {
        "type": "concept",
        "title": "Skills",
        "tags": ["skills", "workflow", "reuse"],
        "summary": "Skills는 반복 작업을 짧은 설명과 실행 규칙으로 포장해 에이전트가 재사용하도록 만드는 운영 단위다.",
        "body": [
            "이 위키의 skills 관련 소스들은 스킬을 단순 텍스트 조각보다 워크플로우 패키지로 설명한다. description 트리거, 사용 조건, 테스트, 배포, 팀 표준화, 프레임워크 조합이 핵심 주제다.",
            "스킬은 많이 만드는 것보다 짧고 정확한 설명, 좋은 경계, 적절한 자동 트리거가 더 중요하다는 시각도 반복된다. 그래서 [[concepts/prompt-constraints]], [[concepts/context-budgeting]], [[concepts/harness-design]]과 함께 읽을 필요가 있다.",
        ],
        "related": [
            "entities/claude-code",
            "concepts/prompt-constraints",
            "concepts/context-budgeting",
            "concepts/harness-design",
            "concepts/claude-code-frameworks",
        ],
        "note": "반복 작업을 재사용 가능한 운영 규칙으로 묶는 단위다.",
    },
    "concepts/hooks": {
        "type": "concept",
        "title": "Hooks",
        "tags": ["hooks", "automation", "guardrails"],
        "summary": "Hooks는 특정 시점에 검증, 차단, 보조 작업을 자동 실행해 에이전트의 행동을 감시하고 보정하는 장치다.",
        "body": [
            "이 위키의 hook 관련 문서는 보안 자동화, 커밋 전 검사, 상태 동기화, 세션 규율 같은 사용 사례를 다룬다. 단순 편의 기능이 아니라 팀 규칙을 실행 시점에 강제하는 운영 계층에 가깝다.",
            "Hooks는 [[concepts/verification-gate]]와 직접 연결되고, 보통 [[entities/claude-code]], [[concepts/harness-design]], [[concepts/automation-workflows]] 안에서 함께 작동한다.",
        ],
        "related": [
            "entities/claude-code",
            "concepts/verification-gate",
            "concepts/harness-design",
            "concepts/automation-workflows",
            "concepts/prompt-constraints",
        ],
        "note": "실행 시점 검증과 가드레일을 자동화하는 장치다.",
    },
    "concepts/vibe-coding": {
        "type": "concept",
        "title": "Vibe Coding",
        "tags": ["vibe-coding", "ai", "craft"],
        "summary": "Vibe coding은 AI와 함께 빠르게 만들되 품질 통제와 취향, 검증 규칙을 어떻게 유지할지에 초점을 두는 작업 방식이다.",
        "body": [
            "이 위키의 vibe coding 관련 소스들은 생산성 상승만이 아니라 디자인 완성도, 기술 퇴화, 테스트 습관, 입문 경로 문제를 함께 다룬다. 즉 속도만 높이는 흐름이 아니라 통제력을 잃지 않는 방식이 중요하다.",
            "그래서 vibe coding은 [[concepts/ai-productivity]], [[concepts/testing-workflows]], [[concepts/harness-design]], [[entities/openai-codex]]와 자주 연결된다.",
        ],
        "related": [
            "concepts/ai-productivity",
            "concepts/testing-workflows",
            "concepts/harness-design",
            "entities/openai-codex",
            "entities/claude-code",
        ],
        "note": "속도와 통제력 사이의 균형을 다루는 작업 방식이다.",
    },
    "concepts/automation-workflows": {
        "type": "concept",
        "title": "Automation Workflows",
        "tags": ["automation", "workflow", "pipelines"],
        "summary": "Automation workflows는 조사, 생성, 검증, 배포, 업로드 같은 단계를 파이프라인으로 묶어 수작업을 줄이는 설계 방식이다.",
        "body": [
            "이 위키의 많은 소스는 자동화를 단일 모델 호출보다 단계형 오케스트레이션으로 다룬다. 리서치 파이프라인, 영상 제작, 마케팅 팀 운영, 애니메이션 생성, CLI 조합 등 표현은 달라도 공통적으로 단계와 산출물을 분리한다.",
            "이 개념은 [[concepts/agent-orchestration]], [[concepts/harness-design]], [[concepts/video-automation-pipeline]], [[concepts/verification-gate]]와 촘촘히 연결된다.",
        ],
        "related": [
            "concepts/agent-orchestration",
            "concepts/harness-design",
            "concepts/video-automation-pipeline",
            "concepts/verification-gate",
            "entities/claude-code",
        ],
        "note": "수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.",
    },
    "concepts/ai-productivity": {
        "type": "concept",
        "title": "AI Productivity",
        "tags": ["productivity", "ai", "operations"],
        "summary": "AI productivity는 단순 속도보다 품질 저점, 인지 비용, 팀 운영, 결과 재사용까지 포함한 생산성 관점이다.",
        "body": [
            "생산성 관련 소스들은 AI가 실제로 시간을 아껴 주는 순간과 숨은 비용을 함께 보여 준다. 인지 부채, 기술 퇴화, 팀 시니어리티 약화, 컨텍스트 핑퐁, 검증 누락 같은 리스크가 대표적이다.",
            "따라서 이 개념은 [[concepts/context-budgeting]], [[concepts/testing-workflows]], [[concepts/harness-design]], [[concepts/vibe-coding]]과 함께 읽을수록 입체적으로 보인다.",
        ],
        "related": [
            "concepts/context-budgeting",
            "concepts/testing-workflows",
            "concepts/harness-design",
            "concepts/vibe-coding",
            "concepts/automation-workflows",
        ],
        "note": "속도뿐 아니라 품질과 인지 비용까지 포함한 생산성 관점이다.",
    },
    "concepts/context-engineering": {
        "type": "concept",
        "title": "Context Engineering",
        "tags": ["context", "engineering", "memory"],
        "summary": "Context engineering은 모델에게 무엇을 어떤 순서와 형식으로 보여 줄지 설계해 품질과 비용을 함께 관리하는 작업이다.",
        "body": [
            "이 위키의 context engineering 관련 문서는 파일 읽기 순서, 세션 요약, 장기 기억 연결, statusline, memory 축약, 외부 도구 연결까지 폭넓은 층위를 포함한다. 컨텍스트 관리가 곧 비용 관리이자 품질 관리라는 시각이 핵심이다.",
            "이 개념은 [[concepts/context-budgeting]], [[concepts/mcp]], [[concepts/llm-wiki]], [[entities/notebooklm]]과 특히 강하게 맞닿아 있다.",
        ],
        "related": [
            "concepts/context-budgeting",
            "concepts/mcp",
            "concepts/llm-wiki",
            "entities/notebooklm",
            "entities/claude-code",
        ],
        "note": "무엇을 얼마나 어떤 형식으로 보여 줄지 설계하는 작업이다.",
    },
    "concepts/prompt-engineering": {
        "type": "concept",
        "title": "Prompt Engineering",
        "tags": ["prompt-engineering", "instructions", "control"],
        "summary": "Prompt engineering은 모델에게 작업 목표와 제약을 전달하는 문장 설계이지만, 이 위키에서는 운영 규칙과 검증까지 포함한 제어 기술로 다뤄진다.",
        "body": [
            "프롬프트 관련 소스들은 예쁜 문장을 만드는 법보다 행동 범위를 좁히고 우회 경로를 막는 법에 집중한다. DO & DON'T, 반복 배치, 태그 기반 사고 숨김, 트리거 문구처럼 제어 장치가 중요하게 다뤄진다.",
            "따라서 이 개념은 [[concepts/prompt-constraints]], [[concepts/verification-gate]], [[concepts/skills]]과 직접 연결된다.",
        ],
        "related": [
            "concepts/prompt-constraints",
            "concepts/verification-gate",
            "concepts/skills",
            "concepts/harness-design",
            "entities/claude-code",
        ],
        "note": "지시 문장을 운영 규칙 수준으로 설계하는 기술이다.",
    },
    "concepts/rag": {
        "type": "concept",
        "title": "RAG",
        "tags": ["rag", "retrieval", "memory"],
        "summary": "RAG는 모델이 한 번의 컨텍스트 창으로 다루기 어려운 문서 코퍼스를 검색·회수해 활용하도록 만드는 구조다.",
        "body": [
            "이 위키에서는 RAG가 LightRAG 같은 그래프 기반 접근과 NotebookLM 같은 연구 보조 도구, 그리고 LLM Wiki 같은 영속적 마크다운 지식층과 비교되며 논의된다.",
            "즉 RAG는 단독 기술이 아니라 [[concepts/context-engineering]], [[entities/notebooklm]], [[concepts/llm-wiki]]와 함께 판단해야 하는 기억 전략으로 다뤄진다.",
        ],
        "related": [
            "concepts/context-engineering",
            "entities/notebooklm",
            "concepts/llm-wiki",
            "entities/claude-code",
            "concepts/automation-workflows",
        ],
        "note": "대규모 문서 기억과 회수를 다루는 검색 기반 구조다.",
    },
    "concepts/statusline": {
        "type": "concept",
        "title": "Statusline",
        "tags": ["statusline", "context", "telemetry"],
        "summary": "Statusline은 세션 상태, 컨텍스트 사용량, 현재 모드 같은 운영 신호를 실시간으로 보여 주는 보조 인터페이스다.",
        "body": [
            "이 위키의 statusline 관련 문서는 이를 단순 꾸밈 요소가 아니라 운영 계기판으로 다룬다. 컨텍스트 고갈을 조기에 인지하고, 세션 복구와 handoff를 더 안정적으로 만들기 때문이다.",
            "따라서 statusline은 [[concepts/context-engineering]], [[concepts/context-budgeting]], [[concepts/hooks]]와 함께 읽을 때 가치가 커진다.",
        ],
        "related": [
            "entities/claude-code",
            "concepts/context-engineering",
            "concepts/context-budgeting",
            "concepts/hooks",
            "concepts/automation-workflows",
        ],
        "note": "세션 상태와 컨텍스트 사용량을 드러내는 운영 계기판이다.",
    },
    "concepts/design-spec-files": {
        "type": "concept",
        "title": "Design Spec Files",
        "tags": ["design", "spec", "markdown"],
        "summary": "Design spec files는 AGENTS.md, DESIGN.md처럼 에이전트가 지켜야 할 규칙과 스타일을 플레인텍스트로 명세하는 파일 패턴이다.",
        "body": [
            "이 위키에서 spec file 계열 문서는 README와 분리된 에이전트용 규칙 파일이라는 관점을 공유한다. 공통 규칙, 디자인 언어, 팀 운영 표준, UI 시스템 제약을 텍스트로 남겨 여러 에이전트가 동일한 문맥을 읽게 만든다.",
            "따라서 이 개념은 [[concepts/harness-design]], [[concepts/skills]], [[concepts/prompt-constraints]]와 긴밀히 연결된다.",
        ],
        "related": [
            "concepts/harness-design",
            "concepts/skills",
            "concepts/prompt-constraints",
            "concepts/context-engineering",
            "entities/claude-code",
        ],
        "note": "에이전트용 운영 규칙과 디자인 언어를 담는 명세 파일 패턴이다.",
    },
    "concepts/multi-agent-development": {
        "type": "concept",
        "title": "Multi-Agent Development",
        "tags": ["agents", "git", "worktree"],
        "summary": "Multi-agent development는 병렬 작업을 위해 에이전트, 브랜치, worktree, 로그 경계를 함께 설계하는 개발 운영 방식이다.",
        "body": [
            "이 위키의 관련 소스는 멀티 에이전트를 많이 띄우는 것 자체보다, 격리와 handoff를 어떻게 설계할지가 더 중요하다고 본다. git worktree, half-clone, handoff, tail 금지, 중간 로그 차단 같은 규칙이 여기에 속한다.",
            "이 개념은 [[concepts/agent-orchestration]], [[concepts/context-budgeting]], [[concepts/testing-workflows]]와 함께 읽어야 실무적인 의미가 생긴다.",
        ],
        "related": [
            "concepts/agent-orchestration",
            "concepts/context-budgeting",
            "concepts/testing-workflows",
            "concepts/harness-design",
            "entities/gstack",
        ],
        "note": "병렬 에이전트 작업의 격리와 handoff를 다루는 운영 방식이다.",
    },
    "concepts/testing-workflows": {
        "type": "concept",
        "title": "Testing Workflows",
        "tags": ["testing", "verification", "quality"],
        "summary": "Testing workflows는 AI가 만든 결과를 코드 실행, 테스트, 리뷰 절차로 다시 고정해 품질 저점을 끌어올리는 운영 방식이다.",
        "body": [
            "이 위키의 테스트 관련 소스는 TDD, go-loop, 리뷰, handoff 검증, 완료 보고 전 실행 확인을 반복해서 강조한다. 빠른 생성보다 검증 루프가 더 중요하다는 관점이다.",
            "그래서 testing workflows는 [[concepts/verification-gate]], [[concepts/vibe-coding]], [[concepts/ai-productivity]]와 긴밀히 연결된다.",
        ],
        "related": [
            "concepts/verification-gate",
            "concepts/vibe-coding",
            "concepts/ai-productivity",
            "concepts/harness-design",
            "entities/claude-code",
        ],
        "note": "AI 생성 결과를 검증 루프로 묶는 운영 방식이다.",
    },
    "concepts/llm-wiki": {
        "type": "concept",
        "title": "LLM Wiki",
        "tags": ["llm", "wiki", "persistent-memory"],
        "summary": "LLM Wiki는 raw source와 최종 답변 사이에 영속적 마크다운 지식층을 두어 기억과 정리를 누적하는 방식이다.",
        "body": [
            "이 개념은 RAG 대체재라기보다 장기 축적 가능한 메모리 레이어라는 점에서 중요하다. 사람이 원본을 큐레이션하고, LLM이 요약·교차 참조·색인을 담당하는 구조가 핵심이다.",
            "현재 작업 중인 이 저장소 자체도 같은 패턴을 따른다. 그래서 [[concepts/context-engineering]], [[concepts/rag]], [[concepts/design-spec-files]]와 자연스럽게 연결된다.",
        ],
        "related": [
            "concepts/context-engineering",
            "concepts/rag",
            "concepts/design-spec-files",
            "concepts/harness-design",
            "entities/notebooklm",
        ],
        "note": "영속적 마크다운 지식층으로 기억을 누적하는 패턴이다.",
    },
    "concepts/claude-code-frameworks": {
        "type": "concept",
        "title": "Claude Code Frameworks",
        "tags": ["frameworks", "claude-code", "orchestration"],
        "summary": "Claude Code frameworks는 GSD, GStack, Superpowers, claude-howto 같은 운영 레이어를 묶어 비교하는 개념이다.",
        "body": [
            "프레임워크 관련 소스들은 모두 Claude Code 정확도와 운영 품질을 높이려는 시도지만, 각각 제약하는 대상이 다르다고 설명한다. 어떤 것은 프로세스와 검증을, 어떤 것은 컨텍스트와 스킬을, 어떤 것은 팀 오케스트레이션을 강조한다.",
            "따라서 프레임워크 비교는 도구 취향보다 문제 설정의 차이를 읽는 작업이다. [[entities/gstack]], [[entities/superpowers]], [[concepts/skills]], [[concepts/harness-design]]이 핵심 연결점이다.",
        ],
        "related": [
            "entities/gstack",
            "entities/superpowers",
            "concepts/skills",
            "concepts/harness-design",
            "entities/claude-code",
        ],
        "note": "Claude Code 위 운영 레이어들을 비교하는 개념이다.",
    },
    "concepts/ai-systems": {
        "type": "concept",
        "title": "AI Systems",
        "tags": ["ai", "systems", "applications"],
        "summary": "AI systems는 개별 모델 사용을 넘어 데이터, 추론 구조, 인터페이스, 사용자 루프를 결합한 응용 시스템 관점이다.",
        "body": [
            "이 위키에는 주가 예측, 사회 시뮬레이션, AI 애니메이션 생성처럼 코딩 에이전트 바깥의 응용 시스템 사례도 일부 포함된다. 이 사례들은 모델만으로 결과가 나오지 않고 데이터 파이프라인, 시뮬레이션 규칙, 생성 도구 조합이 함께 설계된다는 점을 보여 준다.",
            "따라서 이 개념은 [[concepts/automation-workflows]], [[concepts/ai-productivity]], [[concepts/vibe-coding]]과 느슨하게 연결되며, 위키의 도메인 폭을 넓혀 준다.",
        ],
        "related": [
            "concepts/automation-workflows",
            "concepts/ai-productivity",
            "concepts/vibe-coding",
            "entities/openai-codex",
            "entities/remotion",
        ],
        "note": "모델을 넘어 데이터와 인터페이스가 결합된 응용 시스템 관점이다.",
    },
}


PAGE_CATALOG = {**EXISTING_PAGE_CATALOG}
for page_key, meta in GENERATED_HUBS.items():
    PAGE_CATALOG[page_key] = {"title": meta["title"], "note": meta["note"]}


TAG_TO_PAGES = {
    "claude-code": ["entities/claude-code"],
    "mcp": ["concepts/mcp"],
    "skills": ["concepts/skills"],
    "agents": ["concepts/agent-orchestration"],
    "automation": ["concepts/automation-workflows"],
    "workflow": ["concepts/harness-design"],
    "ai": ["concepts/ai-productivity"],
    "vibe-coding": ["concepts/vibe-coding"],
    "productivity": ["concepts/ai-productivity"],
    "hooks": ["concepts/hooks"],
    "context-engineering": ["concepts/context-engineering"],
    "prompt-engineering": ["concepts/prompt-engineering"],
    "git": ["concepts/multi-agent-development"],
    "anthropic": ["entities/anthropic"],
    "notebooklm": ["entities/notebooklm", "concepts/rag"],
    "rag": ["concepts/rag"],
    "testing": ["concepts/testing-workflows"],
    "superpowers": ["entities/superpowers", "concepts/claude-code-frameworks"],
    "tmux": ["concepts/multi-agent-development"],
    "terminal": ["concepts/automation-workflows"],
    "llm": ["concepts/llm-wiki"],
    "data-engineering": ["concepts/ai-systems"],
    "javascript": ["concepts/vibe-coding"],
    "gemini": ["concepts/ai-systems"],
    "claude": ["entities/anthropic"],
}


TERM_TO_PAGES = {
    "codex": ["entities/openai-codex"],
    "openai": ["entities/openai-codex"],
    "gstack": ["entities/gstack", "concepts/claude-code-frameworks"],
    "superpowers": ["entities/superpowers", "concepts/claude-code-frameworks"],
    "gsd": ["concepts/claude-code-frameworks"],
    "framework": ["concepts/claude-code-frameworks"],
    "tradingview": ["entities/tradingview", "concepts/mcp"],
    "remotion": ["entities/remotion", "concepts/video-automation-pipeline"],
    "capcut": ["entities/capcut", "concepts/video-automation-pipeline"],
    "elevenlabs": ["entities/elevenlabs", "concepts/video-automation-pipeline"],
    "notebooklm": ["entities/notebooklm", "concepts/rag", "concepts/context-engineering"],
    "design.md": ["concepts/design-spec-files"],
    "agents.md": ["concepts/design-spec-files"],
    "statusline": ["concepts/statusline"],
    "hud": ["concepts/statusline"],
    "worktree": ["concepts/multi-agent-development"],
    "tmux": ["concepts/multi-agent-development"],
    "llm wiki": ["concepts/llm-wiki"],
    "llm-wiki": ["concepts/llm-wiki"],
    "paperclip": ["concepts/agent-orchestration"],
    "magic light": ["concepts/video-automation-pipeline", "concepts/ai-systems"],
    "mirofish": ["concepts/ai-systems"],
    "gan": ["concepts/ai-systems"],
    "lstm": ["concepts/ai-systems"],
    "stock": ["concepts/ai-systems"],
    "testing": ["concepts/testing-workflows"],
    "tdd": ["concepts/testing-workflows"],
}


PRIORITY_ORDER = [
    "entities/claude-code",
    "concepts/harness-design",
    "concepts/agent-orchestration",
    "concepts/automation-workflows",
    "concepts/ai-productivity",
    "concepts/mcp",
    "concepts/skills",
    "concepts/hooks",
    "concepts/context-engineering",
    "concepts/prompt-engineering",
    "concepts/context-budgeting",
    "concepts/prompt-constraints",
    "concepts/verification-gate",
    "concepts/testing-workflows",
    "concepts/vibe-coding",
    "concepts/rag",
    "concepts/claude-code-frameworks",
    "concepts/multi-agent-development",
    "concepts/design-spec-files",
    "concepts/statusline",
    "concepts/llm-wiki",
    "entities/anthropic",
    "entities/notebooklm",
    "entities/superpowers",
    "entities/gstack",
    "entities/openai-codex",
    "entities/tradingview",
    "entities/remotion",
    "entities/capcut",
    "entities/elevenlabs",
    "concepts/video-automation-pipeline",
    "concepts/agent-runtime",
    "concepts/ai-systems",
]


class RawDoc:
    def __init__(self, path: Path, title: str, description: str, tags: list[str], body: str):
        self.path = path
        self.slug = path.stem
        self.title = title
        self.description = description
        self.tags = tags
        self.body = body
        self.headings = extract_headings(body)
        self.first_paragraph = extract_first_paragraph(body)
        self.related_pages = compute_related_pages(self)


def render_list(items: list[str]) -> str:
    escaped = []
    for item in items:
        if re.match(r"^[A-Za-z0-9._/-]+$", item):
            escaped.append(item)
        else:
            escaped.append(f'"{item}"')
    return "[" + ", ".join(escaped) + "]"


def clean_yaml_value(value: str) -> str:
    value = value.strip()
    if value.startswith('"') and value.endswith('"'):
        return value[1:-1]
    if value.startswith("'") and value.endswith("'"):
        return value[1:-1]
    return value


def parse_frontmatter(text: str) -> tuple[dict[str, object], str]:
    if not text.startswith("---\n"):
        return {}, text
    _, rest = text.split("---\n", 1)
    frontmatter_text, body = rest.split("\n---\n", 1)
    lines = frontmatter_text.splitlines()
    data: dict[str, object] = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if ":" not in line:
            i += 1
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.rstrip()
        if value.strip() == "":
            items = []
            i += 1
            while i < len(lines) and lines[i].startswith("  - "):
                items.append(clean_yaml_value(lines[i][4:]))
                i += 1
            data[key] = items
            continue
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            inner = value[1:-1].strip()
            parts = []
            if inner:
                parts = [clean_yaml_value(part.strip()) for part in inner.split(",")]
            data[key] = parts
        else:
            data[key] = clean_yaml_value(value)
        i += 1
    return data, body


def extract_headings(body: str) -> list[str]:
    headings = []
    for line in body.splitlines():
        if line.startswith("## "):
            heading = line[3:].strip()
            if heading.lower() == "sources":
                continue
            headings.append(heading)
    return headings


def extract_first_paragraph(body: str) -> str:
    lines = []
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped:
            if lines:
                break
            continue
        if stripped.startswith("<!--") or stripped.startswith("```") or stripped.startswith("## "):
            if lines:
                break
            continue
        if stripped.startswith("- "):
            continue
        lines.append(stripped)
    return " ".join(lines).strip()


def classify_doc(doc: RawDoc) -> str:
    title_lower = doc.title.lower()
    if "비교" in doc.title or " vs " in title_lower:
        return "비교·프레임워크 정리 성격의 문서다."
    if "가이드" in doc.title or "guide" in title_lower or "완전" in doc.title or "정복" in doc.title:
        return "실전 가이드 성격의 문서다."
    if "분석" in doc.title or "해부" in doc.title or "리포트" in doc.title:
        return "분석·해설 성격의 문서다."
    if "만들기" in doc.title or "워크플로우" in doc.title or "자동화" in doc.title:
        return "사례 기반 워크플로우 문서다."
    return "특정 도구나 개념을 실무 관점에서 요약한 문서다."


def compute_related_pages(doc: RawDoc) -> list[str]:
    found = []
    for tag in doc.tags:
        for page in TAG_TO_PAGES.get(tag.lower(), []):
            if page not in found:
                found.append(page)

    haystack = " ".join(
        [doc.slug, doc.title, doc.description, doc.first_paragraph, " ".join(doc.headings)]
    ).lower()
    for term, pages in TERM_TO_PAGES.items():
        if term in haystack:
            for page in pages:
                if page not in found:
                    found.append(page)

    if len(found) < 2:
        for fallback in ["concepts/harness-design", "concepts/ai-productivity", "concepts/agent-orchestration"]:
            if fallback not in found:
                found.append(fallback)
    if "workflow" in doc.tags or "automation" in doc.tags:
        for page in ["concepts/automation-workflows", "concepts/harness-design"]:
            if page not in found:
                found.append(page)
    if "claude-code" in doc.tags and "entities/claude-code" not in found:
        found.append("entities/claude-code")

    ordered = [page for page in PRIORITY_ORDER if page in found]
    return ordered[:6]


def source_page_path(doc: RawDoc) -> Path:
    return SOURCES_DIR / f"{doc.slug}.md"


def page_link(page_key: str) -> str:
    return f"[[{page_key}]]"


def build_source_page(doc: RawDoc) -> str:
    summary = doc.description or doc.first_paragraph or f"{doc.title}를 정리한 소스다."
    heading_text = ""
    if doc.headings:
        selected = ", ".join(doc.headings[:4])
        heading_text = f"주요 섹션은 {selected} 등으로 구성되어 있다."
    tag_text = ""
    if doc.tags:
        tag_text = "핵심 주제는 " + ", ".join(doc.tags[:5]) + " 등이다."
    relation_lines = []
    for page in doc.related_pages:
        meta = PAGE_CATALOG.get(page)
        if not meta:
            continue
        relation_lines.append(f"- {page_link(page)} - {meta['note']}")

    content_lines = [
        "---",
        f"title: {doc.title}",
        "type: source",
        f"tags: {render_list(doc.tags)}",
        f"sources: {render_list([doc.path.name])}",
        f"updated: {TODAY}",
        "---",
        "",
        f"# {doc.title}",
        "",
        summary,
        "",
        "## 내용",
        "",
        summary,
        "",
        f"이 소스는 {classify_doc(doc)}",
    ]
    if tag_text:
        content_lines.append(tag_text)
    if heading_text:
        content_lines.append(heading_text)
    if doc.first_paragraph and doc.first_paragraph != summary:
        content_lines.append(doc.first_paragraph)
    content_lines.extend(
        [
            "",
            "## 관련 페이지",
            "",
            *relation_lines,
            "",
            "## 출처",
            "",
            f"- `raw/{doc.path.name}` - {summary}",
            "",
        ]
    )
    return "\n".join(content_lines)


def build_hub_page(page_key: str, source_docs: list[RawDoc]) -> str:
    meta = GENERATED_HUBS[page_key]
    relation_lines = []
    for related in meta["related"]:
        related_meta = PAGE_CATALOG.get(related)
        if not related_meta:
            continue
        relation_lines.append(f"- {page_link(related)} - {related_meta['note']}")

    source_lines = []
    for doc in source_docs:
        source_lines.append(f"- [[sources/{doc.slug}]] - {doc.description or doc.title}")

    citation_lines = []
    for doc in source_docs:
        citation_lines.append(f"- `raw/{doc.path.name}` - {doc.title}")

    count_sentence = f"현재 위키에서는 {len(source_docs)}개 소스가 이 주제를 다룬다."
    if source_docs:
        sample_titles = ", ".join(doc.title for doc in source_docs[:3])
        count_sentence += f" 대표적으로 {sample_titles} 등이 있다."

    lines = [
        "---",
        f"title: {meta['title']}",
        f"type: {meta['type']}",
        f"tags: {render_list(meta['tags'])}",
        f"sources: {render_list([doc.path.name for doc in source_docs])}",
        f"updated: {TODAY}",
        "---",
        "",
        f"# {meta['title']}",
        "",
        meta["summary"],
        "",
        "## 내용",
        "",
    ]
    lines.extend(meta["body"])
    lines.extend(
        [
            "",
            count_sentence,
            "",
            "## 관련 페이지",
            "",
            *relation_lines,
            "",
            "## 등장 소스",
            "",
            *source_lines,
            "",
            "## 출처",
            "",
            *citation_lines,
            "",
        ]
    )
    return "\n".join(lines)


def parse_raw_docs() -> list[RawDoc]:
    docs = []
    for path in sorted(RAW_DIR.glob("*.md")):
        raw_text = path.read_text(encoding="utf-8")
        frontmatter, body = parse_frontmatter(raw_text)
        title = str(frontmatter.get("title", path.stem))
        description = str(frontmatter.get("description", "")).strip()
        tags = [str(tag).strip() for tag in frontmatter.get("tags", [])]
        docs.append(RawDoc(path, title, description, tags, body))
    return docs


def write_missing_source_pages(docs: list[RawDoc]) -> list[Path]:
    created = []
    SOURCES_DIR.mkdir(parents=True, exist_ok=True)
    for doc in docs:
        path = source_page_path(doc)
        if path.exists():
            continue
        path.write_text(build_source_page(doc), encoding="utf-8")
        created.append(path)
    return created


def write_generated_hubs(docs: list[RawDoc]) -> list[Path]:
    assignments: dict[str, list[RawDoc]] = defaultdict(list)
    for doc in docs:
        for page in doc.related_pages:
            if page in GENERATED_HUBS:
                assignments[page].append(doc)

    created_or_updated = []
    for page_key in sorted(GENERATED_HUBS):
        source_docs = sorted(assignments.get(page_key, []), key=lambda doc: doc.slug, reverse=True)
        target = WIKI_DIR / f"{page_key}.md"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(build_hub_page(page_key, source_docs), encoding="utf-8")
        created_or_updated.append(target)
    return created_or_updated


def parse_wiki_page_metadata(path: Path) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8")
    frontmatter, body = parse_frontmatter(text)
    title = str(frontmatter.get("title", path.stem))
    summary = ""
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        summary = stripped
        break
    return title, summary


def regenerate_index() -> None:
    sections = {
        "sources": sorted(SOURCES_DIR.glob("*.md"), reverse=True),
        "entities": sorted(ENTITIES_DIR.glob("*.md")),
        "concepts": sorted(CONCEPTS_DIR.glob("*.md")),
        "analyses": sorted(ANALYSES_DIR.glob("*.md")),
    }
    counts = sum(len(items) for items in sections.values())

    lines = [
        "# Wiki Index",
        "",
        f"마지막 업데이트: {TODAY} | 총 {counts}개 페이지",
        "",
        "> 이 파일은 LLM이 자동으로 유지합니다. 새 소스가 추가될 때마다 업데이트됩니다.",
        "",
        "---",
        "",
        "## Sources (소스 요약)",
        "",
    ]
    if sections["sources"]:
        for path in sections["sources"]:
            title, summary = parse_wiki_page_metadata(path)
            rel = path.relative_to(WIKI_DIR).with_suffix("")
            lines.append(f"- [[{rel.as_posix()}]] — {summary} | {TODAY}")
    else:
        lines.append("_아직 수집된 소스가 없습니다. `raw/`에 소스를 추가한 후 ingest를 요청하세요._")

    lines.extend(["", "---", "", "## Entities (인물 / 조직 / 제품)", ""])
    if sections["entities"]:
        for path in sections["entities"]:
            title, summary = parse_wiki_page_metadata(path)
            rel = path.relative_to(WIKI_DIR).with_suffix("")
            lines.append(f"- [[{rel.as_posix()}]] — {summary}")
    else:
        lines.append("_엔티티 페이지가 없습니다._")

    lines.extend(["", "---", "", "## Concepts (개념 / 아이디어 / 기술)", ""])
    if sections["concepts"]:
        for path in sections["concepts"]:
            title, summary = parse_wiki_page_metadata(path)
            rel = path.relative_to(WIKI_DIR).with_suffix("")
            lines.append(f"- [[{rel.as_posix()}]] — {summary}")
    else:
        lines.append("_개념 페이지가 없습니다._")

    lines.extend(["", "---", "", "## Analyses (분석 / 비교 / 합성)", ""])
    if sections["analyses"]:
        for path in sections["analyses"]:
            title, summary = parse_wiki_page_metadata(path)
            rel = path.relative_to(WIKI_DIR).with_suffix("")
            lines.append(f"- [[{rel.as_posix()}]] — {summary}")
    else:
        lines.append("_분석 페이지가 없습니다._")

    lines.extend(
        [
            "",
            "---",
            "",
            "## 사용 방법",
            "",
            "1. **소스 추가**: `raw/` 디렉토리에 마크다운 파일을 넣으세요.",
            '2. **Ingest 요청**: "raw/파일명.md를 ingest해줘"라고 말하세요.',
            "3. **질문**: 위키에 쌓인 지식을 바탕으로 질문하세요.",
            '4. **Lint**: "위키 건강 검사 해줘"라고 말하면 LLM이 위키를 점검합니다.',
            "",
        ]
    )
    INDEX_PATH.write_text("\n".join(lines), encoding="utf-8")


def prepend_bulk_log(created_sources: list[Path], hub_paths: list[Path]) -> None:
    header = f"## [{TODAY}] ingest | raw/ 전체 일괄 반영 ({len(created_sources)}개 신규 소스)"
    existing = LOG_PATH.read_text(encoding="utf-8")
    if header in existing:
        return

    total_sources = len(list(SOURCES_DIR.glob("*.md")))
    total_entities = len(list(ENTITIES_DIR.glob("*.md")))
    total_concepts = len(list(CONCEPTS_DIR.glob("*.md")))
    entry = "\n".join(
        [
            header,
            "",
            f"- 소스: raw/*.md 중 미반영 {len(created_sources)}개 파일 일괄 처리",
            f"- 생성/수정 페이지: [wiki/sources/*.md {total_sources}개, wiki/entities/*.md {total_entities}개, wiki/concepts/*.md {total_concepts}개, wiki/index.md, wiki/log.md]",
            "- 주요 업데이트: 남아 있던 raw 소스를 전부 source 페이지로 반영하고, MCP·Skills·Hooks·RAG·Vibe Coding·Frameworks·NotebookLM·GStack 등 반복 주제를 허브 페이지로 추가해 교차 참조 구조를 확장함.",
            "",
        ]
    )
    parts = existing.split("---\n", 1)
    if len(parts) != 2:
        LOG_PATH.write_text(existing + "\n\n" + entry, encoding="utf-8")
        return
    prefix, rest = parts
    updated = prefix + "---\n\n" + entry + rest.lstrip("\n")
    LOG_PATH.write_text(updated, encoding="utf-8")


def main() -> None:
    docs = parse_raw_docs()
    created_sources = write_missing_source_pages(docs)
    hub_paths = write_generated_hubs(docs)
    regenerate_index()
    prepend_bulk_log(created_sources, hub_paths)
    print(f"created_sources={len(created_sources)}")
    print(f"generated_hubs={len(hub_paths)}")


if __name__ == "__main__":
    main()
