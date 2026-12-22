---
layout: ../../layouts/ArticleLayout.astro
title: "Personal Knowledge Engineering — Technical Evolution & Learning Roadmap"
description: "PKE 프로젝트의 버전별 핵심 기능, 기술 개념, 설계 의사결정과 데이터 엔지니어링 관점의 학습 로드맵"
series: "Personal Knowledge Engineering"
seriesId: "personal-knowledge-engineering"
articleType: "deep-dive"
category: "Architecture"
language: "ko"
author: "Seoyeon Cho"
date: "2026-12-17"
tags:
  - Python
  - Data Engineering
  - Data Quality
  - Data Governance
seriesSection: "roadmap"
sectionOrder: 1
---

## 01. Background — 개발 과정에서 기술 지식을 축적하기

Personal Knowledge Engineering(PKE) 프로젝트는 Notion에서 관리하는 기술 지식을 GitHub Pages와 티스토리 등 여러 채널에 발행하기 위한 개인 지식 관리 시스템이다.

자동화 자체도 중요한 목표이지만, 원고를 하나의 데이터 자산으로 바라보고 수집, 변환, 품질 검증, 형상관리, 승인, 발행 이력 관리에 이르는 데이터의 수명 주기를 직접 설계하고 경험하는 데에도 의미를 두고 있다.

AI 주도 개발 방식으로 구현하고 있으나 기능을 실행하는 데에서 그치지 않고, 각 단계에서 어떤 문제를 해결하고 있는지, 어떠한 기술과 설계 원칙이 적용되었는지를 이해하고 기록하고자 한다. 이 문서는 해당 과정을 데이터 엔지니어링 관점에서 정리한 학습 로드맵이다.

- [프로젝트 개요 및 진행 현황](/projects/personal-knowledge-engineering/)
- [Seoyeon Lab — Technical Glossary](/articles/pke-technical-glossary/)
- [Personal Knowledge Engineering 01 — Background & MVP](/articles/personal-knowledge-engineering-01/)

## 02. Technical Evolution — 버전별 개발 및 학습 로드맵

아래 버전은 콘텐츠 발행 파이프라인의 주요 기능 개발 단계에 대응한다. 초기 설정, 데이터 추출, Markdown 변환 모듈의 개별 버전 번호와는 구분한다.

| 버전 | Module | 핵심 기술 개념 | 검증 현황 |
| --- | --- | --- | --- |
| v0.1 | Source Data Inspection | 원천 데이터 이해 및 프로파일링 | 실행 확인 |
| v0.2 | Data Extraction & Preview | 계층형 데이터 추출 및 공개 범위 | 실행 확인 |
| v0.3 | Data Transformation | 정규화, 변환 및 유효성 검증 | 실행 확인 |
| v0.4 | Content Archive | 형상관리, 불변 스냅샷, 멱등성 | 실행 확인 |
| v0.5 | Publication Validator | 데이터 계약, 매핑, 품질 검증 | 실행 확인 |
| v0.6 | Publication Handoff | 시스템 간 인터페이스 및 승인 통제 | 보조 발행 확인 |
| v0.7 | Multi-content Processing | 파라미터화, 범위 격리, 재사용성 | 다중 원고 처리 확인 |
| v0.8 | Publication Event Ledger | 발행 이력, 감사 추적, 참조 무결성 | 개발 환경 테스트 통과, 운영 환경 확인 대기 |
| v0.9 | Local Asset Management | 바이너리, MIME 유형, 콘텐츠 주소 지정, 중복 제거 | 216개 테스트 통과 및 실제 PNG 저장 사용자 확인. Git 커밋 확인 대기 |
| v1.0 후보 | Publication Workflow | 실행 순서, 승인 관문, 부분 실패 복구 | 221개 테스트 통과. 운영 리허설 대기 |

### Quick Reference — 버전별 핵심 개념 및 설명

버전별로 학습한 기술 개념을 빠르게 확인하기 위한 표다. 각 용어를 클릭하면 공통 기술 용어집에서 상세 정의와 실무 적용 사례를 확인할 수 있다. 여러 개발 단계에 걸쳐 사용하는 개념은 관련 버전을 함께 표시한다.

| 버전 | 핵심 개념 (Core Concept) | 쉽게 이해하기 |
| --- | --- | --- |
| v0.1 | [Data Profiling (데이터 프로파일링)](/articles/pke-technical-glossary/#term-data-profiling) | 원천 데이터의 구조, 유형, 건수 및 특성을 미리 분석하는 과정 |
| v0.1 | [Metadata (메타데이터)](/articles/pke-technical-glossary/#term-metadata) | 데이터의 구조, 생성 시각, 소유자 등 데이터를 설명하는 정보 |
| v0.2 | [Pagination (페이지네이션)](/articles/pke-technical-glossary/#term-pagination) | 많은 데이터를 여러 묶음으로 나누어 조회하는 방식 |
| v0.2 | [Hierarchical Data / Recursion (계층형 데이터 / 재귀)](/articles/pke-technical-glossary/#term-hierarchical-data-recursion) | 부모와 자식 관계를 가진 데이터를 하위 요소까지 반복해 탐색하는 방식 |
| v0.3 | [Normalization (데이터 정규화)](/articles/pke-technical-glossary/#term-normalization) | 다양한 데이터 표현을 일관된 규칙에 맞추어 정리하는 작업 |
| v0.3 | [Transformation (데이터 변환)](/articles/pke-technical-glossary/#term-transformation) | 원천 데이터를 목표 시스템에서 사용할 수 있는 형태로 변경하는 작업 |
| v0.3–v0.5 | [Data Validation (데이터 검증)](/articles/pke-technical-glossary/#term-data-validation) | 데이터의 형식, 값 및 관계가 요구 조건을 충족하는지 확인하는 과정 |
| v0.4 | [Configuration Management (형상관리)](/articles/pke-technical-glossary/#term-configuration-management) | 관리 대상의 구성과 변경 이력을 식별하고 통제하는 활동 |
| v0.4 | [SHA-256 (해시 함수)](/articles/pke-technical-glossary/#term-sha-256) | 입력 데이터에서 고정 길이의 해시값을 계산해 변경 감지 등에 사용하는 함수 |
| v0.4 | [Immutable Snapshot (불변 스냅샷)](/articles/pke-technical-glossary/#term-immutable-snapshot) | 특정 시점의 데이터 상태를 별도로 보존하고 변경하지 않도록 관리하는 방식 |
| v0.4 | [Manifest (매니페스트)](/articles/pke-technical-glossary/#term-manifest) | 산출물의 구성, 버전, 승인 정보 및 해시 등을 설명하는 메타데이터 문서 |
| v0.4–v0.8 | [Data Lineage (데이터 계보)](/articles/pke-technical-glossary/#term-data-lineage) | 데이터의 출처, 처리 과정 및 산출물의 연결 관계를 추적하는 개념 |
| v0.4, v0.8 | [Idempotency (멱등성)](/articles/pke-technical-glossary/#term-idempotency) | 동일 작업을 반복해도 최종 결과 상태가 달라지지 않는 성질 |
| v0.4, v0.6, v0.8 | [Atomic Write (원자적 저장)](/articles/pke-technical-glossary/#term-atomic-write) | 불완전한 중간 결과가 완성된 산출물로 노출되지 않도록 저장하는 방식 |
| v0.5 | [Schema (스키마)](/articles/pke-technical-glossary/#term-schema) | 데이터의 필드, 유형 및 구조를 정의한 설계 |
| v0.5 | [Source-to-Target Mapping (원천-목표 매핑)](/articles/pke-technical-glossary/#term-source-to-target-mapping) | 원천 데이터를 어떤 규칙으로 목표 데이터에 반영할지 정의하는 것 |
| v0.5 | [Data Contract (데이터 계약)](/articles/pke-technical-glossary/#term-data-contract) | 제공자와 소비자가 데이터의 구조, 의미, 품질 조건 및 책임을 합의하는 것 |
| v0.5 | [Data Quality Gate (데이터 품질 관문)](/articles/pke-technical-glossary/#term-data-quality-gate) | 품질 조건을 충족한 데이터만 다음 단계로 전달하는 통제 지점 |
| v0.6 | [Payload (페이로드)](/articles/pke-technical-glossary/#term-payload) | 시스템 사이에 전달되는 요청이나 메시지의 실제 내용 |
| v0.6 | [Adapter (어댑터)](/articles/pke-technical-glossary/#term-adapter) | 서로 다른 시스템이나 인터페이스의 차이를 연결하는 구성 요소 |
| v0.6 | [Approval Gate (승인 관문)](/articles/pke-technical-glossary/#term-approval-gate) | 정해진 승인 조건을 충족해야 후속 처리를 허용하는 통제 방식 |
| v0.7 | [Parameterization (파라미터화)](/articles/pke-technical-glossary/#term-parameterization) | 고정된 값을 외부 입력 또는 설정으로 전달하여 처리 로직을 재사용하는 방식 |
| v0.7 | [Scope Isolation (실행 범위 격리)](/articles/pke-technical-glossary/#term-scope-isolation) | 각각의 처리 대상에 대한 데이터 및 설정이 섞이지 않도록 분리하는 것 |
| v0.8 | [Event Ledger (이벤트 원장)](/articles/pke-technical-glossary/#term-event-ledger) | 발생한 사건을 기존 데이터 상태와 별개로 기록하는 구조 |
| v0.8 | [Audit Trail (감사 추적)](/articles/pke-technical-glossary/#term-audit-trail) | 어떤 작업이 어떤 대상과 조건으로 이루어졌는지 이력을 추적하는 개념 |
| v0.5, v0.8 | [Referential Integrity (참조 무결성)](/articles/pke-technical-glossary/#term-referential-integrity) | 데이터의 참조가 실제로 존재하는 올바른 대상을 가리키도록 보장하는 원칙 |
| v0.9 | [Binary data (바이너리 데이터)](/articles/pke-technical-glossary/#term-binary-data) | 이미지 같은 파일을 바이트 단위로 처리 |
| v0.9 | [MIME type and file signature (미디어 유형과 파일 시그니처)](/articles/pke-technical-glossary/#term-mime-type) | 이미지 유형을 표현하고 일부 파일 바이트로 선언과 일치하는지 확인 |
| v0.9 | [Content-addressed storage (콘텐츠 주소 지정 저장)](/articles/pke-technical-glossary/#term-content-addressed-storage) | 파일 내용의 해시로 저장 주소를 정하고 동일 바이트를 재사용 |
| v0.9 | [Canonical serialization (정규 직렬화)](/articles/pke-technical-glossary/#term-canonical-serialization) | 승인 계획을 일정한 바이트 표현으로 바꾸고 해시를 계산 |
| v0.9 | [Asset manifest (자산 매니페스트)](/articles/pke-technical-glossary/#term-asset-manifest) | 스냅샷, 섹션, 이미지와 메타데이터의 관계를 보존 |

## v0.1 — 원천 데이터의 이해

**Source Data Inspection**

> 데이터를 처리하기 전에 우리는 원천 데이터에 대해 무엇을 알아야 할까?

데이터 변환 로직을 설계하기에 앞서 Notion API를 통해 제공되는 데이터의 구조와 특성을 확인했다. 데이터의 내용을 곧바로 변환하는 것이 아니라 어떤 블록 유형이 존재하고, 어떤 형태로 데이터와 메타데이터가 구성되는지 파악하는 과정을 먼저 진행했다.

### 핵심 기능

- Notion 페이지와 Content Registry의 상태 및 채널 확인
- 전체 블록 수, 블록 유형별 건수, 중첩 깊이 등 구조 분석
- Rich Text 유형 및 링크 유무 확인
- 변환에 앞서 지원하지 않는 블록이나 별도 검토가 필요한 요소 식별

### 사용 기술

- Python, Notion API, JSON
- 읽기 전용 진단 모듈, 유형별 집계

### 데이터 엔지니어링 관점

- **Source System Analysis:** 원천 시스템이 어떤 구조로 데이터를 제공하는지 이해한다.
- **Data Profiling:** 데이터의 구조, 유형, 건수 및 예외 항목을 파악한다.
- **Metadata:** 데이터 자체와 데이터를 설명하는 정보를 구분한다.

원천 데이터에 대한 선수지식은 변환 로직 설계와 예외 처리에 필요한 비용을 줄이는 데 도움이 된다. 목표 시스템이 수용할 수 있는 형식도 함께 고려해야 한다.

## v0.2 — 데이터 추출과 계층형 데이터 처리

**Data Extraction & Preview**

> 중첩된 데이터를 어떻게 누락 없이 수집하고, 처리 대상의 범위를 결정할까?

Notion 페이지는 단일 문자열이 아니라 계층형 블록의 집합이다. 목록 조회 결과의 페이지네이션과 자식 블록을 고려해야 완전한 원고를 추출할 수 있다. 또한 내부 검토용 체크리스트와 실제 발행 원고는 분리할 필요가 있다.

### 핵심 기능

- 커서 기반 API 페이지네이션
- 부모·자식 블록의 재귀적 수집
- 발행 대상과 내부 편집 체크리스트의 범위 분리
- 본문 변환 결과를 발행 없이 미리 확인

### 사용 기술

- API Cursor Pagination, Python 재귀 탐색, 중첩 JSON
- 명시적 체크리스트 경계 및 예외 검증

### 데이터 엔지니어링 관점

- **Data Extraction:** 원천 데이터의 누락이나 중복을 줄이기 위한 수집 로직
- **Hierarchical Data:** 부모·자식 관계와 순서를 가진 데이터 처리
- **Data Scope:** 어떤 데이터가 처리 대상이고 어떤 데이터가 내부 관리용인지 결정하는 규칙

추출 성공은 단순한 API 호출 성공과 동일하지 않다. 페이지네이션과 중첩 구조의 완전성, 처리 대상의 적절성까지 확인할 필요가 있다.

## v0.3 — 데이터 정규화와 유효성 검증

**Data Transformation**

> 올바른 형식의 데이터는 항상 유효한 데이터일까?

원천 시스템의 Rich Text, 표, 제목, 목록, 코드 블록 등을 목표 시스템에서 사용할 수 있는 Markdown 또는 HTML로 변환한다. 지원되지 않는 형태나 검토되지 않은 링크는 임의로 변환하지 않고 별도의 검토가 필요하도록 처리한다.

### 핵심 기능

- Rich Text와 블록 유형별 변환
- HTML 이스케이프 및 코드·표·목록 렌더링
- 지원 데이터 유형, 내부 체크리스트, 허용 링크 검증
- 로컬 HTML 미리보기 생성

### 사용 기술

- Python, 정규표현식, HTML, Markdown
- 타입 및 구조 검증, 링크 허용 목록, HTML 이스케이프

### 데이터 엔지니어링 관점

- **Normalization:** 원천 표현을 일관된 형태로 정리한다. 여기서 말하는 정규화는 관계형 데이터베이스의 정규형 설계와는 구분한다.
- **Validation:** 형식뿐 아니라 값의 유효성과 데이터 관계를 확인한다.
- **Transformation:** 원천 표현을 목표 시스템의 요구사항에 적합한 구조로 변환한다.

[관련 글: Notion API와 Python을 통해 이해하는 데이터 엔지니어링의 정규화와 유효성 검증](https://tina-dev-story.tistory.com/419)

## v0.4 — 콘텐츠 형상관리와 불변 스냅샷

**Content Archive**

> 변경되는 데이터의 과거 상태를 어떻게 보존하고, 동일한 처리를 반복해도 중복을 방지할 수 있을까?

검토·승인한 HTML을 별도의 콘텐츠 버전으로 보관한다. Python 소스 코드의 Git 커밋과 콘텐츠의 승인 시점, 파일의 크기와 SHA-256 해시를 Manifest에 함께 기록한다. 같은 산출물을 다시 저장하는 경우 기존 버전을 재사용한다.

### 핵심 기능

- 승인된 본문과 미리보기 버전별 보관
- SHA-256 기반 변경 감지 및 파일 무결성 확인
- Manifest를 통한 변환 코드 커밋과 콘텐츠 버전 연결
- 동일 산출물 재실행 시 버전 재사용
- 임시 저장 후 동일 파일시스템에서 최종 디렉터리로 이동

### 사용 기술

- Python hashlib, SHA-256, Git, JSON Manifest
- 파일 잠금, 임시 디렉터리, 원자적 이름 변경

### 데이터 엔지니어링 관점

- **Versioning & Immutable Snapshot:** 승인 시점의 데이터 상태를 별도 버전으로 보관한다.
- **Data Lineage:** 산출물과 이를 생성한 코드 버전의 관계를 추적한다.
- **Idempotency:** 동일한 입력 및 조건의 반복 처리에서 불필요한 추가 저장 상태를 만들지 않는다.
- **Atomic Storage:** 불완전하게 생성된 파일이 완성된 산출물로 노출되지 않도록 한다.

불변성은 현재 프로그램의 저장 정책이며, 파일시스템에서 외부 수정이나 삭제까지 원천적으로 방지하는 WORM 저장소를 구현한 것은 아니다.

- [상세 아키텍처: Content Versioning & Immutable Snapshot Architecture](/articles/content-versioning-architecture/)
- [관련 글: 데이터 엔지니어링에서 콘텐츠 형상관리와 불변 스냅샷을 활용하는 이유](https://tina-dev-story.tistory.com/420)

## v0.5 — 데이터 계약과 품질 검증

**Publication Validator**

> 시스템은 어떤 데이터를 신뢰하고, 어떤 조건에서 처리를 중단해야 할까?

승인된 HTML 파일이 존재한다는 사실만으로 발행 가능한 데이터라고 판단하지 않는다. 필수 필드, 자료형, 콘텐츠 ID, 버전, 승인 상태를 검증하고 Manifest와 실제 파일의 크기 및 해시가 일치하는지 확인한다. 현재 Notion 원고도 승인된 본문과 다시 비교한다.

### 핵심 기능

- Manifest 필수 필드 및 스키마 검증
- 콘텐츠 식별자와 버전의 일치 여부 확인
- 실제 파일과 메타데이터의 무결성 검증
- 원천 원고 변경 및 현재 승인 상태 확인
- 검증 실패 시 다음 단계 차단

### 사용 기술

- Python, JSON, 정규표현식, SHA-256, 명시적 검증 함수
- 예외 처리, 단계별 오류 코드

### 데이터 엔지니어링 관점

- **Data Contract:** 데이터 제공자와 소비자가 기대하는 구조 및 품질 조건을 명시한다.
- **Source-to-Target Mapping:** 직접 매핑뿐 아니라 해시 계산, 코드 버전 조회, UTC 변환, 콘텐츠 버전 결정 등 생성 규칙을 고려한다.
- **Data Quality Gate:** 계약을 위반한 데이터의 후속 처리를 차단한다.

이는 코드로 구현한 로컬 발행 계약이며, 조직 전체에서 운영하는 데이터 계약 플랫폼을 구축한 것은 아니다.

## v0.6 — 시스템 간 인터페이스와 발행 통제

**Publication Handoff**

> 승인된 데이터를 서로 다른 시스템으로 안전하게 전달하려면 어떻게 해야 할까?

발행 대상 ID, 버전, 제목, 채널, 공개 범위, 산출물 해시 등을 하나의 Payload로 구성했다. Payload의 해시를 통해 발행 요청 자체를 검토하고, 기존 발행 여부에 대해 사용자가 확인한 후 전달 파일을 생성한다.

### 핵심 기능

- 발행 요청 Payload 및 요청 해시 생성
- 발행 대상·제목·공개 범위의 명시적 검토
- 원고와 Payload 변경 여부 재확인
- 수동 중복 확인 후 Handoff 파일 생성
- 최초 티스토리 보조 발행

### 사용 기술

- Python, JSON 직렬화, SHA-256, 채널별 Adapter 모듈
- 잠금 및 임시 저장 후 최종 이동

### 데이터 엔지니어링 관점

- **Interface Design:** 시스템 간 전달 데이터의 구조와 처리 조건을 정의한다.
- **Adapter Pattern:** 채널별 인터페이스 처리를 별도 모듈에 맡긴다.
- **Approval Gate:** 원고 승인과 발행 요청의 검토를 구분한다.
- **Fail-closed:** 불확실한 상태에서는 후속 처리를 허용하지 않는다.

실제 티스토리 게시 버튼, 이미지 및 태그 입력은 자동화하지 않았다. 원격 중복 조회 역시 사용자가 직접 확인한다.

## v0.7 — 파라미터화와 파이프라인 재사용

**Multi-content Processing**

> 하나의 데이터 처리 로직을 여러 처리 대상에 적용하려면 어떻게 설계해야 할까?

특정 원고에 고정되어 있던 실행 범위를 콘텐츠 ID에 따라 선택하도록 변경했다. 같은 미리보기, 승인 보관, 검증 및 Handoff 파이프라인을 두 개의 등록된 콘텐츠에 적용할 수 있게 되었다.

### 핵심 기능

- CLI에서 콘텐츠 ID 및 처리 단계 선택
- 등록된 콘텐츠별 Notion 페이지와 허용 링크 설정
- 콘텐츠별 아카이브 및 Handoff 경로 분리
- 두 번째 티스토리 보조 발행

### 사용 기술

- Python argparse, ContextVar, dataclass, Context Manager
- 콘텐츠 ID 기반 설정과 명시적 허용 목록

### 데이터 엔지니어링 관점

- **Parameterization:** 같은 처리 로직에 다른 실행 파라미터를 적용한다.
- **Scope Isolation:** 처리 대상별 설정과 저장 경로를 분리한다.
- **Reusability:** 유사한 처리를 위한 중복 구현을 줄인다.
- **Regression Testing:** 새로운 대상의 추가가 기존 처리 로직을 변경하지 않는지 검증한다.

현재는 등록된 콘텐츠 ID 두 건을 대상으로 한 실행 범위 분리이며, 임의의 전체 원고를 자동 처리하는 범용 배치 프레임워크는 아니다.

## v0.8 — 발행 이력과 감사 추적

**Publication Event Ledger**

> 데이터가 처리되었다는 사실을 어떻게 기록하고, 어떤 승인본과 연결되는지 추적할까?

승인된 원고의 Manifest에는 승인 시점의 데이터가 기록되어 있다. 실제 발행이 완료되었다고 해서 과거의 승인 Manifest를 덮어쓰는 대신, 발행 결과를 별도의 이벤트로 관리하도록 설계했다.

### 핵심 기능

- 사용자가 확인한 발행 URL과 콘텐츠 ID 및 버전 연결
- 발행 Payload와 실제 승인 산출물의 해시 재검증
- 별도의 로컬 발행 이력 JSON 생성
- 같은 발행 기록의 멱등적 재사용
- 서로 다른 콘텐츠에 동일 URL을 할당하거나 기존 기록을 변경하는 요청 차단

### 사용 기술

- Python, JSON Ledger, SHA-256, UTC Timestamp
- 파일 잠금, 임시 파일, 최종 이름 변경

### 데이터 엔지니어링 관점

- **Event Ledger:** 발생한 이벤트를 기존 상태와 분리해 보존한다.
- **Audit Trail:** 누적된 기록을 통해 어떤 콘텐츠와 버전이 처리되었는지 추적한다.
- **Referential Integrity:** 승인된 산출물과 발행 이벤트의 식별자 및 해시 관계를 코드로 검증한다.
- **Data Governance:** 승인·발행·사후 기록 단계의 책임과 통제를 구분한다.

현재 개발 범위는 콘텐츠 ID별 최초 발행 확인 이벤트 한 건이다. 원격 발행 결과나 URL의 실제 접근 여부를 자동으로 검증하지 않으며, 기록 시각(recorded_at)은 실제 발행 시각과 구분한다. 수정 발행, 삭제 및 재발행 이력과 외부 변경 방지 또는 데이터베이스 수준의 트랜잭션은 이후 확장 범위다.

2026-12-17 기준, 복원된 Python 개발 환경에서 기존 172개와 신규 19개를 포함한 총 191개 테스트가 통과했다. 사용자 PC에서의 검증과 실제 발행 이력 적재는 확인 대기 상태다.

## v0.9 — 승인 스냅샷과 로컬 이미지 자산의 연결

승인된 HTML의 h2/h3 제목을 조회하고 로컬 이미지, 연결 제목, 대체 텍스트를 JSON으로 매핑한다. 사전 실행에서 자산 계획을 검토하고 계획의 SHA-256을 승인하면 이미지와 `assets.json`을 콘텐츠 버전별로 저장한다. 동일 바이트는 번들 안에서 재사용하고 같은 계획의 재실행은 저장된 결과를 다시 검증한다.

2026-12-17에 보관 패키지의 테스트 216개를 재실행했고, 사용자 PC에서 승인 해시로 PNG 저장까지 성공했다는 확인을 받았다. 엔진 저장소 커밋 해시와 원격 반영 여부는 확인 대기다.

## v1.0 후보 — 발행 준비 워크플로우

`prepare-publication`은 승인본과 선택한 로컬 이미지 번들을 점검하고 기존 티스토리 인계 기능을 호출한다. 승인된 페이로드 해시와 사용자의 중복 확인을 받아 로컬 인계 파일을 만든다. 편집기에 이미지 추가, 게시, 발행 URL 확인은 사람이 수행한다. 발행 확인 뒤 별도 원장 명령으로 URL을 기록한다.

회귀·통합 테스트 221개를 통과했다. 개발 통합 검증에는 사전 검토 시 파일 쓰기 방지, 이미지 변조 또는 잘못된 해시 차단, 수동 중복 확인, 기존 인계·원장 중복 차단과 CLI 범위 검증을 포함했다. 운영 리허설은 실제 Notion 승인 상태, 티스토리 편집기, 발행 URL의 원장 적재를 검증하는 단계다. 실패한 준비 단계는 원인을 처리한 후 재실행하며, 기존 인계나 게시 결과가 불명확하면 운영자가 먼저 확인한다.

## 03. Data Lifecycle — 전체 파이프라인과 기술 개념의 연결

| 데이터 수명 주기 | 해당 버전 | 주요 관심사 |
| --- | --- | --- |
| Discover / Extract | v0.1–v0.2 | 원천 이해, 수집 완전성, 데이터 범위 |
| Transform | v0.3 | 변환 규칙, 정규화, 품질 |
| Preserve | v0.4 | 승인본 보존, 변경 감지, 계보 |
| Validate | v0.5 | 계약, 무결성, 처리 자격 |
| Deliver | v0.6 | 인터페이스, 승인 통제 |
| Reuse | v0.7 | 파라미터화, 격리, 재사용 |
| Audit | v0.8 | 실제 처리 이력, 기록과 상태 분리 |
| Manage assets | v0.9 | 로컬 이미지, 매핑, 해시 승인과 무결성 |
| Prepare publication | v1.0 후보 | 단계 연결, 검토, 수동 발행과 원장 기록 |

[Data Lifecycle Management — 데이터 수명 주기 관리](/articles/data-lifecycle-management/)

## 04. Next Steps — 확장할 기술 개념

다음 항목은 구현 완료 기능이 아니라 앞으로 탐구할 계획이다. 세부 버전과 구현 범위는 요구사항 검토 결과에 따라 변경될 수 있다.

| 예정 단계 | 개발 방향 | 탐구할 개념 |
| --- | --- | --- |
| Asset Management 확장 | 승인 자산의 본문 표시와 채널별 업로드 검토 | 객체 저장소, 자산 계보 |
| 운영 안정화 | 실제 환경 리허설, 실패 복구 절차와 운영 지표 확인 | Retry, 장애 처리, Observability |
| Governance | 승인 정책, 역할 및 이력 관리 고도화 | Approval Workflow, Policy-based Control, Stewardship |
| Monitoring | 파이프라인 실행 및 운영 현황 가시화 | 운영 메트릭, 데이터 품질 지표, SLA |

## 05. Learning & Documentation Principles

각 버전에서 기능 구현 및 검증 결과와 함께 핵심 기술 개념을 기록한다. 기술 문서는 GitHub Pages에서 상세 설계와 구현을 중심으로 관리하고, 티스토리에서는 그 기술이 해결하는 문제와 데이터 엔지니어링 업무와의 연결에 초점을 맞춘다.

문서 작성 시 다음 원칙을 적용한다.

- 핵심 기술 개념을 제목으로, 해결해야 할 문제를 부제로 정의한다.
- 구현한 기능, 사용 기술 및 관련 데이터 엔지니어링 개념을 구분한다.
- 실제 실행 결과와 테스트로 확인한 범위를 기록한다.
- AI가 제안한 코드의 의미와 한계를 검토하고 이해한다.
- 계획 중인 기능은 완료된 기능과 구분한다.
- 실무와 개인 프로젝트에서 연결해 이해한 내용을 지속적으로 축적한다.
- 공통 기술 개념의 상세 정의는 기술 용어집을 기준으로 관리하고, 이 로드맵에는 버전별 핵심 개념과 연결 관계를 기록한다.
