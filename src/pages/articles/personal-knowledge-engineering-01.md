---
layout: ../../layouts/ArticleLayout.astro
contentId: "SLAB-1"
title: "개인 기술 자산 관리 시스템의 요구사항과 아키텍처"
description: "Designing a Personal Knowledge & Content Engineering Platform"
series: "Personal Knowledge Engineering"
seriesId: "personal-knowledge-engineering"
articleType: "part"
episode: 1
category: "Architecture"
language: "ko"
author: "Seoyeon Cho"
date: "2026-12-15"
tags:
  - Notion
  - GitHub
  - AI
seriesSection: "overview"
sectionOrder: 1
---

## 1. Background — 왜 이 프로젝트를 시작했는가

AI가 놀라운 속도로 발전함에 따라 개발자와 데이터 엔지니어가 새로운 기술을 접하고 실험할 수 있는 환경이 크게 확대되었다. 하지만 그 과정에서 얻은 지식과 경험을 기록하는 것은 또 다른 문제였으며, 이를 재사용 가능한 기술 자산으로 만드는 것 또한 별개의 과제였다.

여러 AI 모델을 활용하고 다양한 기능과 아이디어를 토대로 분석, 설계, 개발, 검증하는 과정에서 얻은 경험을 잘 정리하고 싶었다. 그러나 현실은 여러 Markdown 파일이 쌓여가는 모습에 가까웠다. 그리고 이를 잘 정리하더라도 다시 블로그에 작성할 것을 생각하면 엄두가 잘 나지 않았다. 실제로 새로운 기술을 실습하다가 그 내용을 어떻게 기록해야 할지 고민하는 과정에서 시작한 작업 자체를 끝까지 마무리하지 못하는 경우도 있었다.

개인의 성향에 따른 차이도 있겠지만, 나는 기술 학습과 개발에 집중하면서도 그 과정에서 생성되는 코드와 기록을 적은 노력으로 관리할 수 있는 자동화 시스템을 만들고 싶었다.

그리고 이러한 아이디어가 실제 자동화 시스템으로 구현된다면, 앞으로 새로운 기술을 배우고 프로젝트를 수행하는 과정에서도 지속적으로 활용할 수 있는 나만의 기술 자산이 되겠다는 생각으로 이 프로젝트를 시작했다.

데이터 엔지니어는 흩어진 데이터를 수집하고, 목적에 맞게 정제하고 가공하여 활용 가능한 형태로 제공한다. 그렇다면 이러한 데이터 엔지니어링의 원리를 개인의 지식과 기술 경험에도 적용할 수 있지 않을까?

이러한 관점에서 시작한 프로젝트가 **Personal Knowledge Engineering**이다.

Seoyeon Lab은 이 개념을 실제로 구현하고 발전시키는 공간으로, 단순히 기술 블로그를 구축하는 것을 넘어 지식과 기술 경험을 수집하고, 관리하고, 변환하고, 발행하는 과정 자체를 엔지니어링의 대상으로 삼고자 한다.

## 2. Problem Definition & Requirements

| 요구사항 | 설계 방향 |
| --- | --- |
| 단일 원천 | Notion에서 원고와 메타데이터 관리 |
| 재사용성 | 원고를 채널에 맞게 변환 |
| 변경 이력 | Git으로 공개 콘텐츠 버전 관리 |
| 공개 제어 | 검토 및 명시적인 승인 후 발행 |
| 확장성 | 한국어 우선, 영문 및 다중 채널 지원 |
| 재현성 | 의존성 고정 및 CI 빌드 검증 |
| 운영성 | 발행 URL과 상태, 오류 이력 관리 |

## 3. Architecture

목표 구조는 Notion → Extract → Transform → Validate → Human approval → Git → CI/CD → GitHub Pages → Feedback이다. 티스토리는 검색 친화적인 별도 초안을 생성하고 수동으로 발행하는 방향으로 계획했다.

| Layer | Component | Responsibility |
| --- | --- | --- |
| Source | Notion | 콘텐츠 원장, 본문, 승인 |
| Processing | Python / AI (계획) | 추출, Markdown 변환, 검증 |
| Version Control | GitHub | 승인된 공개 콘텐츠 이력 |
| Build | Astro | 정적 HTML 생성 |
| CI/CD | GitHub Actions | 의존성 설치, 검사, 빌드 및 배포 |
| Serving | GitHub Pages | 공개 홈페이지 |
| Feedback | Notion (수동 우선) | 발행 상태와 URL 기록 |

첫 단계에서는 수동 End-to-End 발행을 검증하고 반복 작업이 명확해진 후 자동화한다. 홈페이지 저장소와 향후 비공개 처리 엔진 저장소를 분리하는 것도 이 원칙의 일부다.

## 4. Metadata-driven Content Modeling

- Content Registry는 언어별 원고 한 건을 관리 단위로 사용한다. 현재 20개 속성으로 구성했다.
- Content ID는 자동 생성되는 고유 식별자
- Translation Group은 언어별 원고를 묶는 키
- Category, Tags, Content Type, Language, Series는 분류에 사용한다.
- Source 및 Last Modified는 원천과 변경 추적을 지원한다.

**GitHub**와 **티스토리**의 상태, URL, 발행일은 독립적으로 관리한다. 같은 콘텐츠가 한 채널에는 게시되어 있고 다른 채널에는 아직 초안일 수 있기 때문이다. GitHub Path는 저장 위치를 기록한다.

콘텐츠 상태는 Backlog → Draft → In Review → Approved → Published로 운영하며 수정이 필요한 경우 Update Required로 관리한다. Publish Approved는 별도 공개 승인 속성이다.

향후 자동화에서는 승인된 본문 버전을 해시로 검증하고 변경 시 재검토하도록 구현할 계획이다. 현재 체크박스 자체가 기술적인 접근 제어를 강제하는 것은 아니다.

## 5. Technology Selection

- Notion: 기존 기술 기록을 유지하면서 원고와 메타데이터를 관리하기 위한 원천.
- Git/GitHub: 공개 가능한 소스의 버전 및 변경 이력 관리.
- Astro: 서버 런타임 없이 정적 웹사이트로 기술 문서를 제공하는 구성.
- GitHub Actions: 개발 환경에 의존하지 않는 반복 가능한 빌드와 배포.
- Python: 향후 API 추출, 변환, 검증 로직의 구현 언어.

## 6. Implementation — Day 1

2026-12-15 Notion 프로젝트 공간과 Content Registry를 구성하고, 홈페이지 저장소를 생성했다.

Git, Node.js 및 npm 환경을 확인하고 Astro 7.5.1로 홈페이지를 초기화했다. 공통 레이아웃과 컴포넌트를 분리하여 Home, Articles, Projects, About 페이지를 작성했다.

CI와 CD는 분리했다. CI는 Push 및 Pull Request에서 실행되며 npm ci, audit, build, artifact 검증을 수행한다. CD는 초기에는 수동 승인 관점에서 `workflow_dispatch`로 실행하도록 구성했다.

첫 CI 실행(commit cd96083)은 20초에 완료되었으며 Astro 빌드 로그에서 4개 정적 페이지가 403ms에 생성된 것을 확인했다. 이 시간은 해당 실행의 측정값이며 일반적인 성능 지표는 아니다.

```text
dist/
  index.html
  about/index.html
  articles/index.html
  projects/index.html
```

초기 README 기반 홈페이지가 남아 있는 문제는 새 배포 워크플로우가 아직 실행되지 않았기 때문이었다. 별도 Deploy 워크플로우를 수동 실행한 후 최초 배포 완료를 확인했다. 실제 메뉴별 렌더링 및 모바일 검증은 후속 작업이다.

## 7. Troubleshooting & Engineering Decisions

홈페이지를 구축하는 과정에서 라이브러리 간 의존성 문제와 실행 환경의 보안 정책에 따른 오류를 경험했다. 오류 로그를 확인하고, 기존 환경의 보안 정책을 변경하지 않은 채 독립적인 CI 빌드 환경에서 홈페이지의 정적 빌드를 검증했다.

또한 CI의 빌드 성공과 보안 검사 통과는 서로 다른 결과라는 점을 확인했다. 발견된 의존성 취약점은 아직 해결되지 않았으며, 별도의 기술 과제로 관리하고 있다.

이 과정에서 접한 의존성 관리, 버전 호환성, CI/CD 및 보안 검증 개념은 추가 학습과 검증을 거쳐 별도 기술 아티클로 정리할 예정이다.

## 8. Governance — 공개와 비공개 경계

Notion 원고는 공개 승인 전까지 비공개로 유지한다. 공개 Git 저장소에는 승인된 콘텐츠와 소스만 포함하며 drafts/, 환경변수 파일, 의존성 및 빌드 산출물은 추적 대상에서 제외한다. **Gitignore**는 이미 추적된 파일을 보호하거나 접근 권한을 강제하지 않으므로 커밋 대상도 별도로 검토한다.

향후 **API 연결**은 콘텐츠 원장에 필요한 <u>최소 권한을 부여</u>하고 **인증 토큰**은 <u>안전한 환경에 보관</u>한다. AI를 활용하더라도 **기술 정확성과 공개 여부는 직접 검토**한다.

## 9. Current Status & Lessons Learned

| 항목 | 상태 |
| --- | --- |
| Notion 원장 및 문서 | ✅완료 |
| Astro 홈페이지 및 CI/CD | ✅구현 및 최초 배포 완료 |
| 의존성 보안 | Moderate 이슈 미해결 |
| 첫 아티클 End-to-End 발행 | 진행 전 (원고 작성 시점 기준) |
| Notion API 실제 추출 | 미검증 |
| 자동 변환, 증분 처리, AI | 계획 |

💡 이번 단계에서 얻은 핵심은 블로그 구축 자체보다 **반복 가능한 개발 및 발행 구조를 먼저 정의**하는 것이었다. **콘텐츠의 식별과 승인, 채널별 상태를 분리**하면 향후 자동화할 때 제어 지점이 명확해진다.

## 10. Next Steps

- 첫 글을 직접 Markdown으로 변환하고 → 공개 승인 후 → GitHub Pages에 발행한다.
- 이후 Notion API 추출, 변환 로직, 승인 버전 검증, GitHub PR, 증분 처리, 실행 로그 순서로 자동화를 확장한다.
- 각 구현은 후속 글에서 실제 실행 결과와 함께 기록할 예정이다.

## References

- [Seoyeon Lab repository](https://github.com/seoyeonlab/seoyeonlab.github.io)
- [Seoyeon Lab website](https://seoyeonlab.github.io/)
- [css-what advisory — CSS injection](https://github.com/advisories/GHSA-4x64-245j-54h4)
- [css-what advisory — parser stack exhaustion](https://github.com/advisories/GHSA-2xp8-p559-r942)
- [css-what advisory — serializer stack exhaustion](https://github.com/advisories/GHSA-9j36-46c5-8qff)
