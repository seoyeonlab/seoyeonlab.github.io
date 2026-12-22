---
layout: ../../layouts/ArticleLayout.astro
contentId: "SLAB-18"
title: "Content Versioning & Immutable Snapshot Architecture — 콘텐츠 형상관리 설계"
description: "승인된 콘텐츠의 불변 스냅샷, 해시 기반 변경 감지, 원자적 저장 및 Manifest 설계"
series: "Personal Knowledge Engineering"
seriesId: "personal-knowledge-engineering"
articleType: "deep-dive"
category: "Architecture"
language: "ko"
author: "Seoyeon Cho"
date: "2026-12-16"
tags:
  - Python
  - GitHub
  - Governance
seriesSection: "architecture"
sectionOrder: 1
---

## 01. Background — 원고를 데이터 자산으로 바라보기

개인 기술 지식을 여러 채널에 배포하는 파이프라인을 개발하면서 원고 자체의 변경 이력도 관리해야 한다는 요구사항이 생겼다. Git으로 Python 소스 코드를 관리하듯 승인된 콘텐츠와 변환 산출물도 식별하고 보존하고 싶었다. 단순히 최신 파일을 저장하는 것을 넘어 어떤 원고를 어떤 코드로 변환했고 무엇을 승인했는지 추적하는 것이 목표다.

### Problem Statement & Design Requirements

| 요구사항 | 설계 기준 |
| --- | --- |
| 변경 추적 | 승인된 산출물의 이전 버전을 보존 |
| 승인 통제 | 원고 상태와 검토한 산출물 해시를 모두 확인 |
| 재실행 안전성 | 동일 산출물 반복 저장 시 신규 버전 생성 방지 |
| 장애 격리 | 불완전한 파일 집합을 최종 버전으로 노출하지 않음 |
| 추적 가능성 | 콘텐츠 버전과 변환 코드 커밋 연결 |
| 공개 범위 | 내부 원고 및 인증 정보와 공개 문서 분리 |

### Architecture Decision — 저장 전략 비교

| 대안 | 장점 | 한계 |
| --- | --- | --- |
| 최신 파일만 덮어쓰기 | 구현 단순, 저장 공간 절약 | 과거 승인본 소실 |
| Git에 모든 산출물 저장 | 변경 이력과 diff 확인 가능 | 코드와 산출물의 보존 정책 결합, 저장소 증가 |
| 별도 버전별 아카이브 | 승인본 보존, 독립적 수명주기 | 백업 및 메타데이터 관리 필요 |
| 객체 저장소 및 버전 관리 | 확장성과 보존 정책 설정 가능 | 인프라와 운영 비용 추가 |

초기에는 별도 로컬 아카이브를 선택한다. 단일 사용자 MVP에서 외부 인프라를 추가하지 않고 핵심 요구사항을 검증하기 위함이다. 향후 백업 또는 다중 사용자 요구가 생기면 객체 저장소를 검토한다.

## 02. Configuration Management & Dual Versioning

형상관리는 관리 대상 식별, 변경 통제, 상태 기록, 검증을 포함한다. 버전 관리는 그 구성 요소다. 프로그램과 콘텐츠의 변경 주기는 다르므로 두 버전을 독립적으로 관리한다.

| 구분 | Engine Version | Content Version |
| --- | --- | --- |
| 대상 | Python 소스 및 테스트 | 승인된 HTML 산출물 |
| 식별 | Git commit, tag | Content ID, v001 등 |
| 변경 | 기능 개선, 오류 수정 | 콘텐츠 또는 변환 결과 변경 |
| 연결 | Manifest의 `engine_commit` | Manifest의 `artifacts` 및 `content_version` |

### Figure 01. Dual Versioning Architecture

![Dual Versioning Architecture](/images/content-versioning/dual-versioning.svg)

소스 코드 버전과 콘텐츠 버전을 독립적으로 관리하고 Manifest로 연결한다.

## 03. Immutable Snapshot

승인된 콘텐츠를 특정 시점의 산출물로 저장한다. 변경 시 기존 버전을 덮어쓰지 않고 새 버전을 생성한다. 현재 불변성은 애플리케이션의 비덮어쓰기 정책이며 WORM 저장소와 같은 물리적 변경 금지는 아니다.

```text
content-archive/
  CONTENT-ID/
    v001/
      article.html
      preview.html
      manifest.json
    v002/
      article.html
      preview.html
      manifest.json
```

발행용 본문과 검토용 전체 HTML은 서로 다른 산출물이므로 별도의 해시를 관리한다. Markdown 아카이브는 후속 확장 대상이다.

### Version Semantics — 버전과 상태의 분리

버전 번호는 승인된 변환 산출물의 식별자이며 발행 성공 횟수가 아니다. 발행에 실패해도 이미 보존된 승인본은 유지된다. 새 버전 생성과 외부 발행은 독립적인 상태 전이로 관리한다.

| 실행 순서 (예시) | 본문 / 미리보기 해시 | 결과 |
| --- | --- | --- |
| 최초 승인 A | A / PA | v001 생성 |
| 동일 A 재실행 | A / PA | v001 재사용 |
| 원고 수정 B | B / PB | v002 생성 |
| 본문 동일, 미리보기 스타일 변경 | B / PC | 재검토 후 v003 생성 가능 |
| 원고 A로 복귀 | A / PA | 최신 버전과 다르므로 v004 생성 가능 |

위 표는 설계 동작을 설명하는 예시이며 실제 실행 결과는 아니다.

### Figure 02. Content Lifecycle State Machine — 목표 설계

![Content Lifecycle State Machine](/images/content-versioning/lifecycle-state-machine.svg)

이 상태 모델은 개념적 설계이며 Archived는 현재 Notion Status 속성에 추가된 값이 아니다. 과거 승인본은 신규 원고가 Draft로 전환되어도 보존한다.

## 04. Hash-based Change Detection & Idempotency

SHA-256으로 바이트 단위의 변경을 감지한다. 신뢰 가능한 승인 해시와 재생성한 미리보기 해시가 불일치하면 저장을 중단한다. 최신 스냅샷의 본문 및 미리보기 해시가 모두 같으면 기존 버전을 재사용한다. 이전 버전으로 원고를 되돌리는 경우에도 최신 버전과 다르면 신규 버전이 생성될 수 있다.

### Figure 03. Immutable Snapshot & Change Detection

![Immutable Snapshot and Change Detection](/images/content-versioning/immutable-snapshot.svg)

해시 일치만으로 원고의 정확성이나 승인 권한을 증명할 수는 없다. 발행 중복 방지 역시 로컬 저장 멱등성과 별개다.

### Implementation Principle — Hash Comparison

다음 코드는 공개용 설명 예제이며 실제 비공개 구현 전체가 아니다.

```python
from hashlib import sha256

def digest(data: bytes) -> str:
    return sha256(data).hexdigest()

def same_artifacts(previous, body, preview):
    return (
        previous["article_sha256"] == digest(body)
        and previous["preview_sha256"] == digest(preview)
    )
```

해시 계산 대상의 바이트 표현과 범위를 고정해야 한다. HTML의 줄바꿈, UTF-8 인코딩, 렌더러 스타일 변경도 비교 결과에 영향을 준다. 의미상 동일한 원고의 판단과 바이트 단위 동일성 판단은 별개다.

승인 해시는 검토 당시의 정확한 결과물에 연결해야 한다. 승인 이후 원천 원고가 바뀌는 TOCTOU(Time-of-check to time-of-use) 위험을 줄이기 위해 아카이브 시 재검증하며, 실제 발행 단계에서도 보존된 산출물과 승인 증거를 다시 확인하는 것을 목표로 한다.

## 05. Atomic Archive Commit

세 파일을 순차적으로 최종 경로에 쓰면 중간 장애 시 불완전한 버전이 남을 수 있다. 동일 파일 시스템 내 임시 디렉터리에 모두 저장하고 동기화를 요청한 후 최종 버전 경로로 이동하는 방식을 채택했다. 동시 실행은 잠금으로 통제한다.

### Figure 04. Atomic Archive Commit

![Atomic Archive Commit](/images/content-versioning/atomic-archive.svg)

이는 데이터베이스 ACID 전체를 보장하는 것은 아니다. 강제 종료 후 잔여 잠금과 임시 디렉터리, 전원 장애 내구성, 백업은 별도 검토 대상이다.

### Failure Model & Recovery Strategy

| 장애 시점 | 기대 동작 | 남은 검토 |
| --- | --- | --- |
| 임시 파일 쓰기 실패 | 최종 버전 미생성 | 임시 파일 정리 확인 |
| 파일 동기화 실패 | 저장 중단 | 오류 진단 기록 |
| 최종 경로 이동 실패 | 기존 버전 보존 | 재실행 가능 여부 |
| 다른 프로세스가 잠금 보유 | 중복 실행 차단 | 잠금 만료 및 소유자 확인 |
| 프로세스 강제 종료 | 불완전한 staging이 남을 수 있음 | 안전한 복구 절차 |
| 저장 후 외부 발행 실패 | 승인본 보존 | 발행 재시도 및 중복 방지 |

잠금은 협력하는 프로세스 간 충돌을 줄이는 수단이다. 외부 프로그램에 의한 파일 수정까지 방지하지는 않는다. 저장의 원자성과 장애 이후 데이터의 내구성도 별개의 보장이다.

## 06. Manifest & Data Lineage

다음은 설명용 메타데이터 구조다. 실제 해시나 내부 식별자는 공개하지 않는다.

```json
{
  "content_id": "EXAMPLE-01",
  "content_version": "v001",
  "engine_commit": "<commit>",
  "approval_status": "approved",
  "publication_status": "not_published",
  "artifacts": {
    "article.html": {"sha256": "<digest>", "bytes": 123},
    "preview.html": {"sha256": "<digest>", "bytes": 456}
  }
}
```

Manifest는 산출물과 실행 코드, 승인 정보의 연결점을 제공한다. 완전한 재현성을 위해서는 원천 스냅샷, 의존성, 설정 및 렌더링 조건도 필요하다. 발행 이벤트 이력은 스냅샷을 변경하지 않는 별도 원장으로 설계할 예정이다.

### Metadata Contract — 식별성과 무결성

| 필드 | 역할 |
| --- | --- |
| `content_id` | 논리적 콘텐츠 식별자 |
| `content_version` | 승인 산출물 버전 |
| `engine_commit` | 변환 코드의 추적 기준 |
| `artifacts` | 파일별 바이트 수 및 SHA-256 |
| `approval_status` | 승인 상태 기록 |
| `publication_status` | 아카이브 생성 시점의 발행 상태 |

Git commit만으로 실행 환경 전체가 재현되는 것은 아니다. Python 버전, 의존성 잠금 파일, 렌더러 설정, 원천 데이터 버전까지 기록하는 것은 확장 설계다. 승인된 Manifest를 신뢰할 수 있는 위치에 보관해야 무결성 검증의 기준이 된다.

### Figure 05. Artifact Lineage & Publication Events — 목표 설계

![Artifact Lineage and Publication Events](/images/content-versioning/artifact-lineage.svg)

발행 결과는 변경 가능한 외부 시스템의 상태다. 승인 스냅샷 자체와 발행 시도, 성공, 실패 이벤트를 분리하면 과거 승인본을 수정하지 않고 이력을 추가할 수 있다. 외부 에디터가 HTML을 정규화할 가능성도 있으므로 발행 전 파일 무결성과 발행 후 페이지 검증을 구분한다.

## 07. Implementation & Validation

HTML Renderer 단계에서 로컬 테스트 105개가 정상 통과했고 실제 Notion 원고의 HTML 생성 결과도 확인했다. 이후 아카이브 v0.4의 전체 119개 테스트를 로컬에서 통과했다. v0.4.1에서는 내부 편집 체크리스트를 필수 조건에서 선택 조건으로 변경했으며 최초 승인 아카이브 생성에 성공했다.

### Initial Snapshot — 실제 실행 결과

아래는 민감한 로컬 경로를 제외한 실제 반환값이다.

```json
{
  "mode": "approved-html-archive",
  "content_version": "v001",
  "reused": false,
  "files_written": 3,
  "published": 0,
  "publication_authorized": false
}
```

초기에는 내부 체크리스트가 제거된 원고를 경계 검증 정책에서 차단했다. 정상적인 편집 시나리오를 지원하기 위해 체크리스트가 완전히 없는 경우를 허용하되 모호한 경계나 잔여 내부 블록에 대한 차단과 승인 해시 검증은 유지하는 방향으로 개선했다. 이 사례는 필수 제약과 선택 조건을 구분해야 한다는 점을 보여준다.

| 검증 그룹 | 검증 목적 |
| --- | --- |
| 승인 및 해시 | 미승인 또는 변경된 원고 차단 |
| 버전 관리 | 동일 산출물 재사용, 변경 시 새 버전 |
| 무결성 | 기존 산출물 변조 탐지 |
| 장애 대응 | 저장 또는 이동 실패 시 불완전한 최종 버전 방지 |
| 동시 실행 | 잠금 충돌 통제 |

### Testing Strategy — 회귀 테스트와 결함 주입

기존 105개 테스트를 유지하면서 신규 아카이브 테스트 14개를 추가하는 방식은 회귀 테스트 관점에서 중요하다. 신규 기능의 성공뿐 아니라 기존 수집, 변환 및 승인 통제가 그대로 동작하는지 확인한다.

대표적인 학습용 테스트는 다음과 같다.

```python
def test_same_content_reuses_snapshot(self):
    first = self.save()
    second = self.save()
    self.assertEqual(first["archive_path"], second["archive_path"])
    self.assertTrue(second["reused"])
    self.assertEqual(second["files_written"], 0)
```

결함 주입(Fault Injection)은 파일 쓰기나 이동 과정에서 의도적으로 예외를 발생시켜 장애 대응을 확인하는 방식이다. 단위 테스트가 성공해도 실제 Windows 파일 시스템, Notion API, 외부 발행 환경에 대한 통합 검증은 별도로 필요하다.

### Acceptance Criteria — 실제 검증 현황

| 시나리오 | 기대 결과 | 현재 상태 |
| --- | --- | --- |
| v0.4 전체 회귀 테스트 | 119개 정상 통과 | 확인 |
| v0.4.1 회귀 테스트 | 125개 정상 통과 | 로컬 결과 미확인 |
| 승인된 원고 최초 저장 | v001 및 3개 파일 | 실행 결과 확인 |
| 동일 원고 재실행 | reused=true, 신규 파일 0개 | 검증 대기 |
| 원고 변경 후 재승인 | 다음 버전 생성, 기존 버전 유지 | 검증 대기 |
| Manifest 및 저장 파일 해시 대조 | 두 파일 일치 | 검증 대기 |
| 발행 전 해시 검증 | 승인 산출물과 일치 확인 | 후속 개발 |

## 08. Design Trade-offs & Lifecycle

초기에는 로컬 비공개 저장소에 승인 산출물을 보관한다. 공개 GitHub Pages에는 설계 원리와 공개 가능한 예제만 게시한다. 보존 기간, 백업, 복구, 전체 버전 감사 및 Obsidian 내보내기는 후속 과제다. 전체 수명주기 설계는 [Data Lifecycle Management](/articles/data-lifecycle-management/)에서 다룬다.

### Data Engineering Perspective

| 개념 | 콘텐츠 파이프라인 적용 | 일반 데이터 플랫폼과의 연결 |
| --- | --- | --- |
| Immutable Snapshot | 승인 산출물 보존 | 원천 데이터 및 시점별 스냅샷 |
| Change Detection | SHA-256 비교 | 행 변경 감지, 증분 처리 |
| Idempotency | 같은 산출물 재저장 방지 | 재시도 안전성, 중복 적재 통제 |
| Atomic Commit | staging 후 최종 이동 | staging 및 트랜잭션 기반 적재 |
| Data Lineage | 코드와 산출물 연결 | 원천, 변환, 목표 데이터 추적 |

SCD Type 2는 차원 데이터의 유효 기간과 변경 이력을 관리하며, Snowflake Time Travel은 보존 기간 내 과거 데이터 접근을 지원한다. 모두 과거 상태와 관련되지만 이 프로젝트의 파일 스냅샷과 동일한 구현은 아니다.

### Diagrams as Code

아키텍처 그림도 기술 자산이다. Mermaid 원본과 SVG 렌더링에 사용한 Graphviz DOT 소스를 Git으로 관리하고 공개용 SVG와 티스토리용 PNG를 파생 산출물로 보관한다. 그림의 소스와 문서의 버전을 함께 관리하면 설계 변경을 추적할 수 있다.

## 09. Lessons Learned

원고를 데이터 자산으로 바라보면 소프트웨어 형상관리와 데이터 파이프라인의 변경 통제, 멱등성, 무결성 검증을 하나의 설계로 연결할 수 있다. AI가 제안한 구현을 검토하며 선택 근거와 한계를 이해하는 과정도 개발의 일부다.
