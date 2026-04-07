---
title: Claude Code로 유튜브 영상 100% 자동화하기
type: source
tags: [claude-code, video-automation, capcut, elevenlabs, workflow]
sources: [2026-04-07-claude-code-video-automation.md]
updated: 2026-04-07
---

# Claude Code로 유튜브 영상 100% 자동화하기

Claude Code를 오케스트레이터로 두고 기획부터 CapCut 편집 초안 생성까지 자동화하는 사례를 정리한 소스다.

## 내용

이 소스는 `유튜브 PD`라는 메인 스킬이 여러 에이전트를 호출해 레퍼런스 분석, 전략 수립, 대본 작성, TTS, 장면 설계, 이미지/영상 생성, 편집 준비, 업로드 준비까지 분업하는 구조를 설명한다. 각 단계의 결과는 markdown 파일로 저장되어 다음 단계의 입력 컨텍스트로 전달된다.

핵심 주장은 영상 자동화의 병목이 단순한 모델 성능이 아니라 하네스 설계라는 점이다. 소스는 특히 훅과 인트로를 포함한 대본 품질, 장면 단위 분해, 자막 타이밍 정합성, 그리고 편집 툴의 프로젝트 포맷을 데이터 생성 문제로 바꾸는 접근을 중요하게 본다.

편집 자동화 측면에서는 CapCut 프로젝트가 JSON 기반 명세를 읽는 구조를 활용해 이미지, 영상, 음성, 자막, 타임라인 정보를 프로젝트 폴더로 조합하는 방식이 소개된다. 이로 인해 사용자는 초안 프로젝트를 열어 확인하고 export만 수행하는 수준까지 수작업을 줄일 수 있다고 설명한다.

또한 소스는 실제 운영 판단도 함께 다룬다. 정보성 영상에서는 시각 효과보다 대본과 음성 품질이 더 중요하다고 보고, 비용과 시간을 고려해 인트로 구간에만 영상 생성 요소를 집중하는 식의 가성비 최적화를 강조한다.

## 관련 페이지

- [[entities/claude-code]] - 전체 제작 파이프라인을 조율하는 실행 환경으로 등장한다.
- [[entities/capcut]] - JSON 프로젝트 생성 기반의 자동 편집 단계에서 핵심 도구로 쓰인다.
- [[entities/elevenlabs]] - TTS와 자막 생성 단계의 핵심 음성 도구로 언급된다.
- [[concepts/agent-orchestration]] - 여러 에이전트와 파일 산출물로 작업을 분해하는 구조를 설명한다.
- [[concepts/video-automation-pipeline]] - 기획부터 업로드 준비까지 이어지는 단계형 워크플로우를 요약한다.
- [[concepts/harness-design]] - 도메인 지식을 작업 하네스로 옮기는 것이 핵심이라는 교훈을 정리한다.

## 출처

- `raw/2026-04-07-claude-code-video-automation.md` - 유튜브 자동화 사례, 단계별 에이전트 분업, CapCut JSON 편집, 비용 및 병목에 대한 요약.
