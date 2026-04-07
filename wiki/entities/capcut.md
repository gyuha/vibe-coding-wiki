---
title: CapCut
type: entity
tags: [video-editing, json, automation]
sources: [2026-04-07-claude-code-video-automation.md]
updated: 2026-04-07
---

# CapCut

이 위키에서 CapCut은 사람이 직접 편집하던 단계를 프로젝트 명세 생성 문제로 바꾸게 해 주는 편집 도구로 등장한다.

## 내용

소스에 따르면 CapCut 프로젝트는 JSON 기반 편집 명세를 읽는 구조를 활용할 수 있다. 이 점을 이용하면 이미지, 영상, 음성, 자막, 타임라인 정보를 Claude Code가 생성하고, 이를 CapCut 프로젝트 폴더에 넣어 초안 편집 결과를 자동으로 띄우는 흐름이 가능해진다.

이 관점은 편집을 수작업 예술 행위로만 보지 않고 데이터 구조 문제로 재정의한다는 점에서 중요하다. 리소스와 시점을 명세로 만들 수 있으면 확대, 이동, 전환 같은 편집 동작도 자동화 후보가 된다.

다만 자막 타이밍 정합성과 장면 전환의 세밀한 품질은 여전히 어렵다. 소스는 특히 자막 분절과 싱크 오류가 시행착오가 큰 지점이라고 설명하며, 최종 export 버튼은 여전히 사람이 누르는 단계로 남아 있다고 본다.

## 관련 페이지

- [[sources/2026-04-07-claude-code-video-automation]] - CapCut JSON 프로젝트 생성 사례를 다룬 소스 요약이다.
- [[concepts/video-automation-pipeline]] - CapCut이 파이프라인의 편집 단계에서 어떤 역할을 맡는지 설명한다.
- [[concepts/harness-design]] - 편집 동작을 명세 파일 생성 문제로 바꾸는 설계 관점을 정리한다.
- [[entities/claude-code]] - CapCut 프로젝트 생성 로직을 조율하는 상위 실행 환경이다.

## 출처

- `raw/2026-04-07-claude-code-video-automation.md` - CapCut 프로젝트 폴더와 JSON 편집 명세를 자동 생성하는 접근을 설명한다.
