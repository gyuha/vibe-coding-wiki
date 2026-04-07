---
title: Video Automation Pipeline
type: concept
tags: [video, automation, pipeline, youtube]
sources: [2026-04-07-claude-code-video-automation.md]
updated: 2026-04-07
---

# Video Automation Pipeline

Video automation pipeline은 유튜브 영상 제작을 조사, 기획, 생성, 편집, 업로드 준비 단계로 나눈 자동화 흐름이다.

## 내용

소스가 설명하는 파이프라인은 대략 다음 순서로 진행된다: 레퍼런스 영상 수집, 제목·썸네일·댓글까지 포함한 분석, 성공 패턴 추출, 팩트 체크, 전략 선택, 훅 설계, 기획서 작성, 대본 초안과 검수, TTS, 자막 생성, 장면 분해, 이미지·영상 생성, CapCut 편집 초안 생성, 업로드 메타데이터 준비.

이 파이프라인은 모든 단계를 최고 품질로 밀어붙이기보다, 성과 대비 효율을 최적화하는 방향으로 설계된다. 예를 들어 정보성 롱폼 영상에서는 후킹이 중요한 앞부분에만 영상 생성 리소스를 집중하고 나머지는 이미지 중심으로 구성하는 식의 현실적 타협이 포함된다.

또한 최종 업로드까지 자동화 범위를 넓힐 수 있지만, 소스는 CapCut export처럼 일부 인간 개입 지점이 남는다고 설명한다. 따라서 이 개념은 완전 무인화보다 "인간 개입 지점을 최소화한 단계형 자동화"에 가깝다.

## 관련 페이지

- [[concepts/agent-orchestration]] - 이 파이프라인을 여러 에이전트로 나누어 운영하는 구조다.
- [[entities/claude-code]] - 파이프라인 각 단계를 조율하는 실행 환경이다.
- [[entities/elevenlabs]] - 음성 및 자막 단계의 핵심 도구다.
- [[entities/capcut]] - 편집 초안 생성 단계의 핵심 도구다.
- [[concepts/harness-design]] - 파이프라인 단계와 산출물을 먼저 설계해야 한다는 관점이다.
- [[sources/2026-04-07-claude-code-video-automation]] - 이 파이프라인 사례를 정리한 소스다.

## 출처

- `raw/2026-04-07-claude-code-video-automation.md` - 레퍼런스 조사부터 편집 및 업로드 준비까지 이어지는 전체 자동화 흐름을 설명한다.
