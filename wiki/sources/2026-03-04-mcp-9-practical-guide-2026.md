---
title: 실무에서 10개월 써본 MCP 9개 정리: 2026년 필수 vs 대체 가능 vs 주의 필요
type: source
tags: [claude-code, mcp, context-engineering]
sources: [2026-03-04-mcp-9-practical-guide-2026.md]
updated: 2026-04-07
---

# 실무에서 10개월 써본 MCP 9개 정리: 2026년 필수 vs 대체 가능 vs 주의 필요

전 스타트업 CTO가 실무에서 10개월간 사용한 MCP 9개를 필수/선택/주의로 분류하고, 각각의 장단점과 대안을 타임스탬프 근거와 함께 정리합니다.

## 내용

전 스타트업 CTO가 실무에서 10개월간 사용한 MCP 9개를 필수/선택/주의로 분류하고, 각각의 장단점과 대안을 타임스탬프 근거와 함께 정리합니다.

이 소스는 비교·프레임워크 정리 성격의 문서다.
핵심 주제는 claude-code, mcp, context-engineering 등이다.
주요 섹션은 1) MCP 개념과 아키텍처: AI 세계의 USB-C, 2) 필수 MCP: Context7과 Playwright, 3) 선택적 MCP: GitHub, Figma, Sequential Thinking, 4) 주의가 필요한 MCP: Supabase/DB, Vercel, Sentry 등으로 구성되어 있다.
MCP(Model Context Protocol)는 AI에게 눈과 손을 달아주는 범용 연결 표준입니다. 하지만 영상 화자(김플립)의 핵심 메시지는 "무조건 깔아라"가 아니라 오히려 반대에 가깝습니다. MCP 서버가 수백 개지만 전부 설치할 필요 없고, 개발자라면 안 쓰는 게 더 나은 MCP도 많다는 것입니다. [근거](https://youtu.be/jHejYZLz6_U?t=60) 이 글에서는 10개월 실무 경험을 바탕으로 선별된 9개 MCP를 **필수**, **선택**, **주의** 로 분류해 정리합니다.

## 관련 페이지

- [[entities/claude-code]] - 이 위키의 중심 실행 환경이거나 주요 비교 대상 도구다.
- [[concepts/mcp]] - 외부 시스템을 모델과 연결하는 표준 프로토콜이다.
- [[concepts/context-engineering]] - 무엇을 얼마나 어떤 형식으로 보여 줄지 설계하는 작업이다.

## 출처

- `raw/2026-03-04-mcp-9-practical-guide-2026.md` - 전 스타트업 CTO가 실무에서 10개월간 사용한 MCP 9개를 필수/선택/주의로 분류하고, 각각의 장단점과 대안을 타임스탬프 근거와 함께 정리합니다.
