---
title: Claude를 TradingView에 연결하면 무엇이 달라질까: TradingView MCP 구조 정리
type: source
tags: [claude-code, mcp, automation]
sources: [2026-04-06-claude-tradingview-mcp.md]
updated: 2026-04-07
---

# Claude를 TradingView에 연결하면 무엇이 달라질까: TradingView MCP 구조 정리

Lewis Jackson의 영상을 바탕으로, Claude Code와 TradingView MCP를 연결해 차트 이미지를 보내는 대신 실시간 코드·값 기반으로 차트를 조작하고 rules.json, Pine Script, morning brief까지 이어지는 흐름을 정리합니다.

## 내용

Lewis Jackson의 영상을 바탕으로, Claude Code와 TradingView MCP를 연결해 차트 이미지를 보내는 대신 실시간 코드·값 기반으로 차트를 조작하고 rules.json, Pine Script, morning brief까지 이어지는 흐름을 정리합니다.

이 소스는 특정 도구나 개념을 실무 관점에서 요약한 문서다.
핵심 주제는 claude-code, mcp, automation 등이다.
주요 섹션은 1) 핵심 아이디어: Claude가 이미지를 읽는 것이 아니라 차트의 "코드와 값"을 읽는다, 2) 내부 동작 원리: Inspect, CDP, MCP를 통해 실시간 페이지 상태에 붙는다, 3) 설치 흐름: 복잡한 수작업 대신 one-shot setup prompt, 4) `rules.json` 은 전략의 기억장치이고, `Pine Script` 는 실행 가능한 전략 형식이다 등으로 구성되어 있다.
AI로 차트를 읽는다고 할 때 많은 사람이 떠올리는 방식은 비슷합니다. TradingView 화면을 캡처해서 AI에 올리고, 거기서 해석을 받는 방식입니다. 그런데 Lewis Jackson의 영상은 이 접근 자체가 이미 늦고 부정확하다고 지적합니다. 대신 **Claude가 TradingView의 화면 이미지를 보는 것이 아니라, 차트 뒤에서 바뀌는 코드와 값 자체를 읽게 만들자** 는 쪽으로 갑니다. [영상 2:17](https://youtu.be/vIX6ztULs4U?t=137) [영상 3:17](https://youtu.be/vIX6ztULs4U?t=197)

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[concepts/automation-workflows]] - 수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.
- [[concepts/mcp]] - 외부 시스템을 모델과 연결하는 표준 프로토콜이다.
- [[entities/tradingview]] - MCP 기반 실시간 차트 분석 연결 사례다.

## 출처

- `raw/2026-04-06-claude-tradingview-mcp.md` - Lewis Jackson의 영상을 바탕으로, Claude Code와 TradingView MCP를 연결해 차트 이미지를 보내는 대신 실시간 코드·값 기반으로 차트를 조작하고 rules.json, Pine Script, morning brief까지 이어지는 흐름을 정리합니다.
