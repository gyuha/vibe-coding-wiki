---
title: TradingView
type: entity
tags: [product, charts, mcp]
sources: [2026-04-06-claude-tradingview-mcp.md]
updated: 2026-04-07
---

# TradingView

TradingView는 Claude Code가 MCP를 통해 실시간 차트와 규칙 파일을 다루는 외부 분석 도구 사례로 등장한다.

## 내용

이 위키에서 TradingView는 이미지 스크린샷이 아니라 값과 코드 기반 차트 조작으로 연결되는 예시다. 차트 해석, Pine Script, rules.json, morning brief 같은 실무 흐름이 함께 논의된다.
즉 TradingView는 [[concepts/mcp]]가 실제로 어떤 외부 시스템 연결 가치를 만드는지 보여 주는 대표 사례다. [[entities/claude-code]]와 [[concepts/automation-workflows]]도 함께 연결된다.

현재 위키에서는 1개 소스가 이 주제를 다룬다. 대표적으로 Claude를 TradingView에 연결하면 무엇이 달라질까: TradingView MCP 구조 정리 등이 있다.

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/mcp]] - 외부 시스템을 모델과 연결하는 표준 프로토콜이다.
- [[concepts/automation-workflows]] - 수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.
- [[concepts/context-engineering]] - 무엇을 얼마나 어떤 형식으로 보여 줄지 설계하는 작업이다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.

## 등장 소스

- [[sources/2026-04-06-claude-tradingview-mcp]] - Lewis Jackson의 영상을 바탕으로, Claude Code와 TradingView MCP를 연결해 차트 이미지를 보내는 대신 실시간 코드·값 기반으로 차트를 조작하고 rules.json, Pine Script, morning brief까지 이어지는 흐름을 정리합니다.

## 출처

- `raw/2026-04-06-claude-tradingview-mcp.md` - Claude를 TradingView에 연결하면 무엇이 달라질까: TradingView MCP 구조 정리
