---
title: Impeccable 분석: AI 하네스에 디자인 언어를 주입하는 1개 스킬과 20개 명령
type: source
tags: [skills, agents, prompt-engineering]
sources: [2026-03-23-impeccable-design-language-ai-harnesses.md]
updated: 2026-04-07
---

# Impeccable 분석: AI 하네스에 디자인 언어를 주입하는 1개 스킬과 20개 명령

pbakaus/impeccable 저장소와 공식 사이트를 바탕으로, Impeccable이 Anthropic의 frontend-design를 어떻게 확장하고, 왜 여러 AI 하네스에 맞춘 디자인 운영 레이어로 읽어야 하는지 정리합니다.

## 내용

pbakaus/impeccable 저장소와 공식 사이트를 바탕으로, Impeccable이 Anthropic의 frontend-design를 어떻게 확장하고, 왜 여러 AI 하네스에 맞춘 디자인 운영 레이어로 읽어야 하는지 정리합니다.

이 소스는 분석·해설 성격의 문서다.
핵심 주제는 skills, agents, prompt-engineering 등이다.
주요 섹션은 1) Impeccable는 AI Slop를 "취향 부족"이 아니라 "디자인 언어 부족"으로 본다, 2) 핵심 구조는 "1개 베이스 스킬"보다 "20개 명령 체계"에 있다, 3) 진짜 기술 포인트는 "단일 소스에서 여러 AI 하네스로 변환하는 빌드 시스템"이다, 4) Anthropic 원본과 비교하면, Impeccable는 "생성 지침"을 "운영 체계"로 확장한다 등으로 구성되어 있다.
`pbakaus/impeccable` 가 흥미로운 이유는 "예쁜 프런트엔드 프롬프트 모음" 수준에서 끝나지 않기 때문입니다. 이 프로젝트는 디자인 품질 문제를 단순한 취향이나 모델 성능의 문제가 아니라, **AI에게 줄 수 있는 디자인 어휘와 평가 기준이 부족한 문제** 로 다시 정의합니다. 공식 사이트가 강조하듯, 사용자가 `vertical rhythm` 같은 말을 모르면 모델에게 그 수준의 수정을 요청하기도 어렵습니다.

## 관련 페이지

- [[concepts/agent-orchestration]] - 여러 역할과 단계를 분리해 조율하는 구조를 다루는 개념이다.
- [[concepts/skills]] - 반복 작업을 재사용 가능한 운영 규칙으로 묶는 단위다.
- [[concepts/prompt-engineering]] - 지시 문장을 운영 규칙 수준으로 설계하는 기술이다.

## 출처

- `raw/2026-03-23-impeccable-design-language-ai-harnesses.md` - pbakaus/impeccable 저장소와 공식 사이트를 바탕으로, Impeccable이 Anthropic의 frontend-design를 어떻게 확장하고, 왜 여러 AI 하네스에 맞춘 디자인 운영 레이어로 읽어야 하는지 정리합니다.
