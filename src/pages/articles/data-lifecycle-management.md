---
title: "Deep Dive | Data Lifecycle Management & Content Versioning"
description: "개인 지식 관리 파이프라인의 데이터 수명주기, 콘텐츠 버전 관리 및 무결성 검증 아키텍처"
pubDate: 2026-12-16
---

# Data Lifecycle Management & Content Versioning

개인 지식 관리 시스템에서 원고를 여러 플랫폼으로 발행하는 과정은 단순한 포맷 변환으로 끝나지 않는다. 생성된 산출물을 어디에 저장하고, 어떤 버전을 승인하고, 언제 삭제할 것인지도 설계해야 한다. 이 글은 Personal Knowledge Engineering 프로젝트에서 이러한 문제를 데이터 엔지니어링 관점으로 정리한 설계 기록이다.

## 01. Background

Notion 원고를 API로 수집하고 공개 범위를 검증한 뒤 HTML과 Markdown으로 변환하는 파이프라인을 개발하고 있다. HTML 미리보기 생성까지 실제 실행했으며, 당시 로컬 단위 테스트 105개가 통과했다. 그러나 테스트 통과는 외부 발행이나 전체 운영 정책의 구현을 의미하지 않는다.

원고의 변경 이력과 승인된 산출물을 보존하고, 반복 실행에 따른 중복 발행을 방지하며, 불필요한 임시 파일을 관리하는 것이 다음 설계 목표다.

## 02. Lifecycle Architecture

```text
Notion (SSOT)
    |
Extraction → Validation → Transformation
    |
Local Staging (HTML / Markdown)
    |
Human Review → Approval + Integrity Validation
    |
Versioned Private Archive
    |
    +-- Tistory (HTML)
    +-- GitHub Pages (Markdown)
    +-- Obsidian Vault (Markdown, planned)
    |
Publication Registry / Audit History
```

원본 작성 위치는 Notion으로 유지한다. 변환된 산출물은 원본과 구분하며, 승인된 버전만 발행 대상으로 삼는다. 위 구조는 목표 아키텍처이며, 아카이브와 승인 연계 및 자동 발행은 아직 구현 전이다.

## 03. Data Classification & Storage Strategy

| 데이터 | 저장 위치 | 관리 방식 |
|---|---|---|
| 원본 및 원고 메타데이터 | Notion | SSOT, 장기 보관 |
| Python 소스 및 테스트 | Private Git repository | Commit, Tag, Release |
| 미승인 변환 결과 | Local staging | 임시 보관, 외부 전송 금지 |
| 승인된 HTML / Markdown | Private content archive | 불변 버전별 스냅샷 |
| 발행 이력 및 해시 | Publication Registry | 버전과 채널별 추적 |
| 실행 및 오류 로그 | Restricted log storage | 최소 정보 기록 |
| 인증 정보 | 별도 보안 설정 | 소스 및 산출물에서 제외 |

소스 코드와 콘텐츠 산출물은 변경 주기와 접근 정책이 다르므로 저장 영역을 분리하는 방향을 선택했다. 공개 저장소에는 공개가 승인된 글과 설계 설명만 포함한다.

## 04. Retention Policy

초기 정책 제안은 임시 산출물 7일, 일반 실행 로그 90일, 오류 로그 180일이다. 원본, 승인된 산출물과 발행 이력은 장기 보관하되 삭제 요청이나 보안 사고 대응이 필요한 경우 예외 정책을 적용한다. 기간은 운영 경험에 따라 조정한다.

자동 삭제는 아직 구현하지 않았다. 임시 파일 정리 시 승인된 스냅샷이나 진행 중인 작업을 제거하지 않도록 범위 검증이 필요하다. 로그에는 토큰이나 원고 전문을 기록하지 않는다. Git 이력에 들어간 민감 데이터는 단순 파일 삭제만으로 제거되지 않는다는 점도 고려해야 한다.

## 05. Content Versioning

Engine Version은 프로그램의 변경 이력을, Content Version은 승인된 콘텐츠의 변경 이력을 나타낸다. 두 버전은 독립적으로 관리한다.

```text
content-archive/
  ARTICLE-001/
    v001/
      article.html
      manifest.json
    v002/
      article.html
      article.md
      manifest.json
```

위 경로는 예시이며 실제 비공개 아카이브 저장소는 아직 결정되지 않았다. 승인된 산출물은 기존 버전을 덮어쓰지 않고 보관한다. 채널별 승인 범위도 별도로 기록한다. HTML만 승인되었다면 Markdown까지 승인되었다고 간주하지 않는다.

## 06. SHA-256 & Data Integrity

SHA-256은 입력 바이트를 256비트 해시로 변환하는 암호학적 해시 함수다. 결과를 16진수로 표현하면 64자다. 동일한 바이트는 동일한 해시를 생성하며, 입력이 바뀌면 일반적으로 해시도 달라진다.

```python
import hashlib
from pathlib import Path

payload = Path("article.html").read_bytes()
digest = hashlib.sha256(payload).hexdigest()
```

현재 HTML 생성 과정에서 해시를 계산한다. 향후 승인 시점의 해시를 신뢰할 수 있는 저장소에 기록하고 발행 직전 전송 대상 바이트와 비교할 계획이다. 일치하지 않으면 발행을 중단하고 재승인을 요구한다.

해시는 승인 자체를 증명하지 않으며 내용의 정확성이나 기밀성을 보장하지 않는다. 미리보기 전체 HTML과 플랫폼에 전달할 본문 HTML이 다르다면 각각의 해시를 구분해야 한다. 플랫폼의 HTML 정규화 결과 역시 원본 바이트와 동일하다고 가정할 수 없다.

## 07. Manifest & Metadata Management

Manifest는 산출물의 식별자, 생성 환경, 파일 크기, 해시 및 승인 정보를 연결하는 메타데이터다. 다음은 목표 스키마의 예시다. 실제 승인 또는 발행 기록이 아니다.

```json
{
  "content_id": "ARTICLE-001",
  "content_version": 1,
  "engine_version": "example-version",
  "engine_commit": null,
  "artifact": {
    "format": "html",
    "file_name": "article.html",
    "file_size_bytes": null,
    "sha256": null
  },
  "approval_status": "pending",
  "approved_at": null,
  "publication_channel": "Tistory",
  "publication_status": "not_published",
  "publication_url": null
}
```

승인된 아카이브에는 실제 해시, 크기, 엔진 커밋, 승인 정보가 채워져야 한다. 발행 이력은 스냅샷의 원본을 변경하지 않고 별도 기록으로 관리할 수 있다.

## 08. Data Lineage & Auditability

콘텐츠 ID, 원본 버전 또는 수집 스냅샷, 엔진 커밋, 변환 규칙, 산출물 해시, 승인 및 발행 기록을 연결하면 데이터의 이동 경로를 추적할 수 있다. 정확한 재현을 위해서는 원천 데이터의 변경 가능한 참조만으로는 부족하며 필요한 입력 스냅샷과 환경 정보도 보존해야 한다.

해시를 이용한 변경 감지는 중복 발행 방지의 기반이다. 다만 멱등성을 확보하려면 콘텐츠 버전과 발행 채널을 식별하는 키, 발행 결과 확인, 실패 후 재시도 정책도 필요하다. 원천 변경 감지와 변환 후 산출물 변경 감지도 구분한다.

## 09. Multi-channel Knowledge Distribution

Notion을 원본으로 유지하면서 HTML은 Tistory, Markdown은 GitHub Pages와 향후 Obsidian Vault에 활용한다. Obsidian 내보내기에서는 파일명, 링크, 첨부파일, Frontmatter 및 동기화 충돌 정책을 추가로 검토해야 한다. 초기에는 단방향 내보내기를 목표로 하며 양방향 동기화를 가정하지 않는다.

## 10. Implementation Roadmap

| 기능 | 상태 |
|---|---|
| Notion 수집 및 재귀 블록 수집 | 구현 및 실행 확인 |
| 공개 범위 필터링 / Markdown 변환 | 구현 |
| HTML 미리보기 및 SHA-256 생성 | 구현 및 로컬 실행 확인 |
| Python 소스 Git 버전 관리 | 운영 중 |
| 승인 HTML 버전별 보관 / Manifest | 다음 구현 목표 |
| 승인 해시와 발행 대상 비교 | 다음 구현 목표 |
| Tistory 자동 발행 | 미구현 |
| Markdown 아카이브 및 발행 이력 | 계획 |
| 보존 기간 및 자동 삭제 | 계획 |
| Obsidian Export Adapter | 계획 |

첫 번째 자동 발행에서는 승인된 HTML 보관, Manifest, 발행 직전 검증을 우선 구현한다. 이후 변경 감지와 수명주기 자동화를 단계적으로 확장한다.

## 11. Lessons Learned

변환에 성공한 데이터와 운영 가능한 데이터는 구분되어야 한다. 데이터 엔지니어링의 책임은 데이터를 생성하는 데서 끝나지 않고, 어떤 데이터가 어떤 경로로 이동하며 어느 시점까지 보존되어야 하는지 정의하는 데까지 이어진다.

이 프로젝트에서는 AI를 활용하여 설계 및 구현 초안을 빠르게 만들고 있다. 그러나 기술적 의사결정의 근거, 검증 시나리오, 실제 실행 결과와 한계를 이해하는 과정은 별도로 중요하게 다루고자 한다. 데이터 수명주기 관리 역시 도구를 추가하는 것보다 관리 대상과 정책을 명확히 하는 데서 시작한다.

---

© 2026 Seoyeon Cho · All Rights Reserved
