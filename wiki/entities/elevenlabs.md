---
title: ElevenLabs
type: entity
tags: [tts, voice, subtitles]
sources: [2026-04-07-claude-code-video-automation.md]
updated: 2026-04-07
---

# ElevenLabs

이 위키에서 ElevenLabs는 영상 자동화 파이프라인의 음성 생성과 자막 생성 구간을 담당하는 도구로 등장한다.

## 내용

소스는 대본이 확정된 뒤 ElevenLabs를 통해 TTS 음성을 만들고, 그 결과를 바탕으로 자막을 생성하는 흐름을 설명한다. 이 단계는 이후 장면 길이 산정, CapCut 타임라인 구성, 최종 편집 초안 생성의 기초 데이터가 된다.

운영 측면에서도 ElevenLabs는 중요한 비용 항목으로 제시된다. 발표자 경험상 20분 분량 영상에서 가장 큰 직접 비용이 TTS에 들어가며, 전체 영상당 비용 추정의 중심을 차지한다.

동시에 가장 큰 품질 리스크 중 하나도 이 단계에 있다. 소스는 자막 싱크와 문장 분절 기준이 실제 자동화에서 가장 까다로운 부분이라고 설명한다.

## 관련 페이지

- [[sources/2026-04-07-claude-code-video-automation]] - ElevenLabs가 TTS와 자막 단계에서 어떻게 쓰이는지 설명하는 소스 요약이다.
- [[concepts/video-automation-pipeline]] - 음성 생성과 자막 생성이 전체 파이프라인에서 어떤 연결점인지 정리한다.
- [[concepts/harness-design]] - 비용과 정합성 문제를 고려해 TTS 단계를 설계하는 중요성을 보여 준다.
- [[entities/capcut]] - ElevenLabs 출력물은 이후 CapCut 프로젝트 명세 입력으로 이어진다.

## 출처

- `raw/2026-04-07-claude-code-video-automation.md` - ElevenLabs 기반 TTS, 자막 생성, 비용과 자막 정합성 이슈를 설명한다.
