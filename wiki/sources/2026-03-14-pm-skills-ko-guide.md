---
title: pm-skills-ko 분석: 한국어 PM 스킬 마켓플레이스를 실제로 쓰기 좋은 구조로 옮긴 방식
type: source
tags: [skills, workflow, claude]
sources: [2026-03-14-pm-skills-ko-guide.md]
updated: 2026-04-07
---

# pm-skills-ko 분석: 한국어 PM 스킬 마켓플레이스를 실제로 쓰기 좋은 구조로 옮긴 방식

lucas-flatwhite/pm-skills-ko 저장소를 기준으로, 8개 플러그인과 65개 스킬, 36개 워크플로가 어떻게 한국어 번역과 검증 스크립트까지 포함한 PM용 AI 마켓플레이스로 구성되는지 정리합니다.

## 내용

lucas-flatwhite/pm-skills-ko 저장소를 기준으로, 8개 플러그인과 65개 스킬, 36개 워크플로가 어떻게 한국어 번역과 검증 스크립트까지 포함한 PM용 AI 마켓플레이스로 구성되는지 정리합니다.

이 소스는 분석·해설 성격의 문서다.
핵심 주제는 skills, workflow, claude 등이다.
주요 섹션은 이 저장소를 "한국어 번역본" 이상으로 봐야 하는 이유, 저장소 구조는 PM 업무 흐름 자체를 플러그인으로 쪼개 놓았다, 핵심 단위는 SKILL 하나가 아니라 "Skill + Command + Plugin" 삼단 구조다, `/discover` 하나만 봐도 이 저장소가 "템플릿"이 아니라 "프로세스"라는 걸 알 수 있다 등으로 구성되어 있다.
`lucas-flatwhite/pm-skills-ko` 는 단순히 README만 한국어로 바꾼 저장소가 아닙니다. README, 플러그인 README, 커맨드 문서, SKILL 문서, 그리고 `validate_plugins.py` 까지 함께 보면, 이 저장소는 원본 `pm-skills` 를 한국어 사용자에게 바로 설치하고 실행할 수 있는 **플러그인 컬렉션**으로 재구성한 형태에 가깝습니다.

## 관련 페이지

- [[concepts/harness-design]] - 작업 규칙과 산출물 구조를 설계하는 상위 개념이다.
- [[concepts/automation-workflows]] - 수작업을 단계형 파이프라인으로 치환하는 설계 방식이다.
- [[concepts/skills]] - 반복 작업을 재사용 가능한 운영 규칙으로 묶는 단위다.
- [[entities/anthropic]] - Claude 생태계와 운영 원칙의 배경 조직이다.

## 출처

- `raw/2026-03-14-pm-skills-ko-guide.md` - lucas-flatwhite/pm-skills-ko 저장소를 기준으로, 8개 플러그인과 65개 스킬, 36개 워크플로가 어떻게 한국어 번역과 검증 스크립트까지 포함한 PM용 AI 마켓플레이스로 구성되는지 정리합니다.
