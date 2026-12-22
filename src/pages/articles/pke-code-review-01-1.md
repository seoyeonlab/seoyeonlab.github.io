---
layout: ../../layouts/ArticleLayout.astro
title: "01-1. Project Structure & CLI Architecture"
description: "PKE 발행 엔진의 프로젝트 구조, 모듈화, CLI 진입점과 Python argparse 코드 리뷰"
series: "Personal Knowledge Engineering"
seriesId: "personal-knowledge-engineering"
articleType: "deep-dive"
category: "Architecture"
language: "ko"
author: "Seoyeon Cho"
date: "2026-12-22"
tags:
  - Python
  - CLI
  - Software Architecture
  - Data Engineering
seriesSection: "code-review"
sectionOrder: 101
---

> 코드 리뷰 · 2026-12-22 · 기준 커밋 b367b18 (리뷰용 소스 스냅샷 `pke-code-review.zip`). 실제 소스 정적 리뷰이며, 이번 학습에서 새 테스트 실행이나 코드 수정은 하지 않았다. Python 문법에 아직 익숙하지 않은 상태에서 실행 구조와 인자 분석을 먼저 이해하는 것을 목표로 한다.

[Implementation & Code Review 시리즈](/series/personal-knowledge-engineering/implementation-code-review/) · [PKE 프로젝트](/series/personal-knowledge-engineering/)

## 01. Background — 학습 목표

- 전체 소스 코드의 역할과 관계를 파악한다.
- 모듈화(Modularization), 관심사 분리(Separation of Concerns), CLI Architecture의 관계를 이해한다.
- 명령어를 입력하면 Python 프로그램이 어떻게 시작되고 입력값을 어떻게 분석하는지 이해한다.

전체 코드의 실행 분기 및 예외 처리는 **01-2. Command Dispatch & Execution Control**에서 이어서 학습할 예정이다. 다음 편에서는 `publish.py`의 원본 42줄과 실행 분기를 함께 살펴본다.

## 02. 프로젝트 구조

코드 리뷰의 대상은 Git 커밋 `b367b18`을 기준으로 하며, 총 32개의 Python 파일로 구성되어 있다. 이 중 16개는 기능 구현 파일이며, 나머지 16개는 233개의 테스트 메서드를 포함하는 테스트 파일이다.

다음은 각 소스 코드의 주요 역할에 따라 분류한 것으로, 실제 저장소의 디렉터리 구조와는 구분된다.

| 분류 | 모듈 | 책임 |
| --- | --- | --- |
| 실행 | `publish.py` | 공통 CLI 진입점 및 작업 분기 |
| 제어 | `publication_scope.py` | 콘텐츠 범위 선택, 등록된 페이지와 링크 통제 |
| 제어 | `publication_progress.py` | 콘텐츠 등록, 로컬 진행 상태 조회 |
| 설정 | `config.py` | 설정 읽기 |
| 수집 | `extract.py` | 승인 후보 조회 |
| 수집 | `extract_blocks.py` | Notion 블록 추출 |
| 수집 | `tistory_inspect.py` | 원고 진단 |
| 변환 | `markdown_converter.py` | Markdown 변환 |
| 변환 | `tistory_preview.py` | 메모리 내 미리보기 |
| 변환 | `tistory_html.py` | HTML 미리보기 생성 |
| 저장 | `content_archive.py` | 승인된 HTML 및 Manifest 보관 |
| 검증 | `publication_validator.py` | 발행 전 검증 |
| 자산 | `asset_management.py` | 이미지 계획과 로컬 자산 저장 |
| 발행 | `publication_workflow.py` | 자산 검증과 발행 준비 통합 |
| 발행 | `tistory_publishing_adapter.py` | Tistory 수동 발행용 handoff 생성 |
| 이력 | `publication_ledger.py` | 사용자 확인에 기반한 발행 이벤트 기록 |

추가 환경 파일: `pyproject.toml`, `uv.lock`, `.python-version`, `.env.example`, `.gitignore`, `README.md`. 테스트 파일은 `test_*.py` 16개.

## 03. 모듈화와 관심사 분리

모듈화는 단순히 소스 코드를 여러 파일로 나누는 것이 아니라, 각 기능의 역할과 책임을 고려하여 프로그램을 구성하는 과정이다. 이때 관심사 분리는 각 기능이 서로 다른 책임을 갖도록 설계하는 원칙으로, 모듈의 역할과 경계를 설정하는 기준이 된다. 이러한 설계를 통해 코드의 재사용성과 유지보수성을 높일 수 있다.

| 개념 | 의미 | 적용 |
| --- | --- | --- |
| Module | Python 코드를 담는 단위 | 각 .py 파일 |
| Modularization | 기능 단위로 나누어 구성하는 방법 | archive, validation, assets 등의 분리 |
| Separation of Concerns | 서로 다른 책임을 분리하는 설계 원칙 | 입력 해석, 데이터 수집, 변환, 검증, 저장의 분리 |
| Reusability | 공통 코드를 반복 활용 | 콘텐츠 ID만 변경하여 동일 엔진 사용 |
| Maintainability | 이해 및 수정의 용이성 | 변경할 기능과 관련된 테스트 중심으로 검토 |

PKE 프로젝트에서는 데이터 수집, 변환, 검증, 저장 등의 기능을 분리함으로써 각 모듈의 역할을 명확히 하고, 기능 변경이나 테스트 시 영향을 받는 범위를 줄이고자 하였다.

## 04. CLI Architecture — 명령어 실행 구조

앞서 살펴본 기능별 모듈을 사용자가 하나의 공통된 방식으로 실행할 수 있도록 PKE 프로젝트에서는 CLI(Command Line Interface)를 구성하였다. 

CLI는 사용자가 명령어를 통해 프로그램과 상호작용할 수 있도록 하는 인터페이스이다. PKE에서는 `publish.py`를 공통 진입점(Entrypoint)으로 두고, 명령어를 통해 처리 대상과 실행할 작업을 지정하도록 설계하였다.

다음은 특정 콘텐츠의 HTML 미리보기를 생성하기 위한 명령어이다.

```powershell
.\.venv\Scripts\python.exe publish.py --content-id SLAB-16 preview
```

| 입력 요소 | 구분 | 의미 |
| --- | --- | --- |
| `.\.venv\Scripts\python.exe` | Python Interpreter | 가상환경 Python 실행기 |
| `publish.py` | Entrypoint | 공통 진입점 |
| `--content-id SLAB-16` | Option 및 값 | 처리할 콘텐츠 선택 |
| `preview` | Positional Argument | 실행할 작업(stage) |
| stage 뒤의 옵션 | Additional Arguments | 선택한 단계에 전달할 추가 인자 |

### 전체 실행 흐름과 책임

| 구분 | 책임 | PKE 적용 | 학습 범위 |
| --- | --- | --- | --- |
| CLI Interface | 사용자 명령어 수신 | PowerShell | 01-1 |
| Program Entrypoint | 프로그램 실행 시작 | `publish.py`, `main()` | 01-1 |
| Argument Parsing | 입력값 해석 및 기본 유효성 검증 | `argparse` | 01-1 |
| Command Dispatch | 실행할 작업 결정 | `modules` 딕셔너리 및 분기 | 01-2 |
| Execution Control | 처리 범위와 실행 조건 제어 | `select_scope`, 예외 처리 | 01-2 |
| Business Logic | 실제 콘텐츠 처리 | 모듈별 `main()` | 01-2 이후 |
| Output | 결과 반환 | JSON, HTML, Manifest 등 | 01-2 이후 |

논리적 실행 흐름

```txt
[01-1] CLI Interface
             ↓
       Program Entrypoint
             ↓
       Argument Parsing
             ↓
[01-2] Command Dispatch / Execution Control
             ↓
       Business Logic
             ↓
       Output
```

위 구조에서 `publish.py`는 모든 콘텐츠 처리 기능을 직접 수행하는 것이 아니라, 사용자의 명령어를 분석하고 실행할 기능을 선택하여 해당 모듈에 작업을 위임하는 역할을 담당한다.

이번 글에서는 명령어 입력부터 프로그램의 실행 시작점, 입력값 분석까지의 과정을 살펴보고자 한다.

## 05. Entrypoint — 프로그램은 어디에서 시작하는가?

### Docstring과 import (L1–12)

```python
"""Select a registered content ID and run one existing publication stage."""
import argparse
from contextlib import ExitStack
from publication_scope import select_scope
import tistory_html
import content_archive
import publication_validator
import tistory_publishing_adapter
import publication_ledger
import asset_management
import publication_workflow
import publication_progress
```

- **Docstring:** 모듈, 함수 등의 목적과 사용 방법을 설명하는 문자열(현재 파일에서는 모듈의 목적을 설명)
- **argparse**: 명령줄 인자를 분석하기 위해 제공되는 Python 표준 라이브러리 모듈
- **ExitStack:** 여러 Context Manager의 종료 처리를 관리 (자세한 내용은 01-2에서 학습 예정)
- **select_scope 및 나머지 모듈**: 프로젝트 내부에 구현된 함수와 모듈을 불러옴

### 직접 실행과 진입 함수 (L41–42)

```python
if __name__ == '__main__':
    raise SystemExit(main())
```

코드를 정의하는 것과 실행하는 것은 다른 일이다. Python이 파일을 직접 실행하면 `__name__`은 `'__main__'`이 된다. 이 조건이 참이므로 main()을 실제로 호출한다. 다른 파일에서 import publish하면 조건이 거짓이므로 main()이 자동 실행되지 않는다.

SystemExit는 main()의 반환값을 프로그램 종료 상태에 반영하는 방식이다.

이러한 구조를 통해 프로그램을 직접 실행할 수 있을 뿐만 아니라, 테스트 코드에서도 `main()` 함수를 독립적으로 호출할 수 있다.

## 06. Argument Parsing — 입력값은 어떻게 분석되는가?

```python
def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--content-id', required=True, metavar='ID')
    p.add_argument('stage', choices=['preview','archive','validate','handoff','record','assets','prepare-publication','register','status'])
    p.add_argument('stage_args', nargs=argparse.REMAINDER)
    a = p.parse_args(argv)
```

### 1. main(argv=None): 함수의 입력 정의

`main(argv=None)`은 실제 명령줄에서 인자를 전달받거나 프로그램 내부에서 인자 목록을 직접 전달받을 수 있도록 구성한 함수이다. 

`argv`가 None인 경우에는 `parse_args()`가 실제 명령줄 인자를 읽는다. 반면 테스트 코드에서는 다음과 같이 인자 목록을 직접 전달하여 명령어 실행 상황을 재현할 수 있다.

```python
# 개념 설명용 예시 — 실제 실행 시 preview 단계로 이어질 수 있다.
main(['--content-id', 'SLAB-16', 'preview'])
```

### 2. ArgumentParser: 입력 규칙을 선언

```python
p = argparse.ArgumentParser(description=__doc__)
```

ArgumentParser 객체를 생성하고 변수 `p`에 저장한다. `description`은 도움말에 표시할 설명이며, 여기서는 모듈 상단에 작성한 Docstring을 사용한다.

이 과정은 입력을 분석하기 위한 준비 단계이며, 실제 명령줄 인자의 분석은 이후 `parse_args()`에서 수행된다.

### 3. add_argument: 입력 규칙 추가

| 코드 | 쉽게 이해하면 |
| --- | --- |
| `'--content-id'` | 이름이 있는 옵션을 정의 |
| `required=True` | 반드시 입력해야 함 |
| `metavar='ID'` | 도움말에 표시할 이름, 실제 ID 검증은 아님 |
| `'stage'` | 입력 순서에 따라 읽는 위치 인자 |
| `choices=[...]` | 허용된 작업 이름만 선택 가능 |
| `'stage_args'` | 단계 이후 추가 입력을 저장하는 인자 |
| `nargs=argparse.REMAINDER` | stage 뒤에 남은 인자를 모아 해당 모듈에 전달할 수 있도록 함 |

테이블 정의서에서 컬럼명과 필수 여부, 허용값 등을 정의한 후 실제 데이터를 검사하는 것과 유사한 접근이다. 다만 ArgumentParser는 CLI 입력 형식에 대한 규칙을 정의할 뿐 Notion 등록 상태나 원고 승인 여부를 검증하지는 않는다.

### 4. parse_args: 실제 명령어 분석

```python
a = p.parse_args(argv)
```

**[입력 분석]** 앞에서 정의한 입력 규칙에 따라 실제 입력값을 분석

**[정상 처리]** 입력 규칙 충족 시, 분석 결과를 Namespace 객체로 반환하고, 변수 `a`에 저장

**[오류 처리]** 필수 인자가 누락되거나 허용되지 않은 Stage가 입력된 경우, 오류 메시지를 출력하고 실행을 중단

```powershell
.\.venv\Scripts\python.exe publish.py --content-id SLAB-16 preview
```

| 분석된 속성 | 값 | 의미 |
| --- | --- | --- |
| `a.content_id` | `'SLAB-16'` | 대상 원고 |
| `a.stage` | `'preview'` | 실행 단계 |
| `a.stage_args` | `[]` | 단계 뒤에 별도 추가 인자가 없음 |

```python
# 분석 결과를 표현한 예시
Namespace(content_id='SLAB-16', stage='preview', stage_args=[])
```

여기까지는 사용자 입력을 해석하는 과정이며, 실제 Notion 데이터 수집이나 HTML 파일 생성은 이후의 실행 단계에서 이루어진다.

## 07. CLI 실행 및 입력 규칙 확인

앞서 살펴본 `ArgumentParser`의 입력 규칙이 실제 CLI에서 어떻게 표현되는지 확인하기 위해 `--help` 명령어를 실행하였다.

```powershell
.\.venv\Scripts\python.exe publish.py --help
```

#### 1. 실행 결과

![Figure 01. CLI Help Output — 명령줄 인자 및 실행 단계 확인](/images/pke/code-review/01-1/cli-help-output.png)

*Figure 01. CLI Help Output — 명령줄 인자 및 실행 단계 확인 / Source: 실제 실행 화면*

#### **2. 소스 코드와 실행 결과 비교**

| 코드 설정 | 실행 결과 확인 항목 |
| --- | --- |
| `ArgumentParser(description=__doc__)` | 프로그램 설명 |
| `required=True` | 필수 인자 지정 여부 |
| `metavar='ID'` | 도움말 내 인자 표시 이름 |
| `choices=[...]` | 선택 가능한 Stage 목록 |
| `nargs=argparse.REMAINDER` | 추가 인자 표시 |

소스 코드에서 정의한 입력 규칙이 실제 CLI의 사용 방법과 도움말에 반영되는 것을 확인할 수 있다.

<details>
<summary>학습 용어 정리</summary>

| 용어 | 의미 |
| --- | --- |
| CLI | 명령어를 이용하는 사용자 인터페이스 |
| Entrypoint | 프로그램 실행 시작 지점 |
| Docstring | 모듈이나 함수의 목적을 설명하는 문자열 |
| Import | 다른 모듈을 불러오는 것 |
| Argument | 프로그램이나 함수에 전달하는 값 |
| Argument Parser | 명령줄 인자를 분석하는 도구 |
| Positional Argument | 입력 위치로 의미가 결정되는 인자 |
| Optional Argument | --content-id처럼 이름이 있는 옵션 인자. required=True를 통해 필수로 지정 가능 |
| Namespace | 분석된 입력값을 속성별로 담는 객체 |

</details>

## 08. Data Engineering Perspective

데이터 엔지니어링에서도 처리 대상이나 실행 조건이 달라질 때마다 새로운 프로그램을 개발하지 않고, 공통 처리 로직에 필요한 파라미터를 전달하여 재사용하는 경우가 많다.

PKE 프로젝트에서도 Content ID와 실행 단계 등을 외부에서 입력받도록 설계함으로써, 새로운 원고가 추가되더라도 처리 로직을 매번 수정하지 않고 동일한 발행 엔진을 사용할 수 있도록 하였다.

| PKE 구현 | 연결 개념 |
| --- | --- |
| Content ID 입력 | 파이프라인 실행 파라미터 |
| stage 선택 | 작업 단계 지정 |
| 모듈화 | ETL/ELT의 단계별 책임 분리 |
| required 및 choices | 입력 필수 여부와 허용값 검증 |
| 테스트 가능한 main(argv) | 자동화 및 회귀 테스트 가능성 |

이러한 설계는 처리 로직의 재사용뿐만 아니라 변경 범위의 최소화, 반복 작업의 표준화, 유지보수 측면에서도 의미가 있다.

### 향후 개선 방향 (미반영)

<details>
<summary>[참고] Workflow Orchestration — 파이프라인 운영 개선</summary>

현재 PKE는 사용자가 각 단계의 명령어를 직접 실행하는 구조이다. 향후 작업 간의 의존 관계, 실행 일정, 실패 시 재시도 등을 자동으로 관리하는 방식으로 확장할 수 있다. 이를 워크플로 오케스트레이션(Workflow Orchestration) 관점에서 살펴볼 수 있으며, 사람의 검토와 승인 절차는 별도로 유지한다.

CLI 사용성 개선과는 달리 파이프라인 전체의 운영 방식에 관한 개선 아이디어이다. 

</details>

<details>
<summary>[참고] CLI Architecture 개선 — argparse Subparser</summary>

현재 CLI에서 `publish.py --help`를 실행하면 공통 옵션과 작업 목록을 확인할 수 있다. 각 작업은 서로 다른 추가 입력값을 필요로 한다.

| 실행 단계 | 추가 인자 예시 |
| --- | --- |
| preview | 별도 단계 인자 없이 Content ID 기반 실행 |
| archive | 승인된 Preview Hash |
| validate | 콘텐츠 버전, Preview Hash |
| assets | 콘텐츠 버전, 이미지 매핑 파일 |
| record | 실제 발행 URL, 승인된 Payload Hash |

현재는 공통 CLI가 argparse.REMAINDER를 통해 단계 뒤의 추가 인자를 모으고, 선택된 모듈로 전달한다. 개별 모듈이 자신의 명령줄 인자를 분석한다.

**Subparser란?**

하나의 CLI에서 하위 명령어별로 입력 규칙과 도움말을 정의하는 argparse의 기능이다.

```txt
현재 구조
공통 ArgumentParser
  → 추가 인자 수집 (REMAINDER)
  → 작업별 모듈로 전달
  → 개별 모듈에서 인자 분석

Subparser 활용 구조 (개선 대안)
공통 ArgumentParser
  → preview / archive / validate Subparser
  → 각 단계의 입력 규칙 분석
  → 작업별 모듈 실행
```

**Python 코드 예시 (개념 설명용, 실제 PKE 소스 아님)**

```python
import argparse

parser = argparse.ArgumentParser()

subparsers = parser.add_subparsers(dest="stage")

preview = subparsers.add_parser("preview")

archive = subparsers.add_parser("archive")
archive.add_argument(
    "--approve-preview-sha256",
    required=True
)
```

공통 Parser 내부에 preview와 archive라는 하위 Parser를 정의한 예시다. Subparser를 활용하면 작업별 입력 규칙과 도움말을 공통 CLI에서 일관되게 관리할 수 있다. 다만 현재 구조에서도 모듈별 도움말을 제공할 수 있으므로 반드시 변경해야 하는 것은 아니다.

**현재 결정:** 기존 구조를 유지한다. Subparser는 오류 수정이 아니라 향후 사용성 및 유지보수 개선 시 검토할 설계 대안이다. 이번 학습에서는 실제 구현된 인자 분석 구조를 이해하는 것이 우선이다.

</details>

## 09. Reflections

![Figure 02. 프로젝트 구현에서 개발 역량 내재화까지](/images/pke/code-review/01-1/engineering-competency.webp)

*Figure 02. 프로젝트 구현에서 개발 역량 내재화까지*

*Source: Seoyeon Lab (AI-assisted illustration using ChatGPT)*

AI의 지원을 받아 혼자서는 구현하기 상당히 어려웠을, 어쩌면 시작할 엄두조차 내지 못했을 프로젝트를 구현했다는 점이 놀랍다. 현재는 주요 기능의 구현을 마치고 검증, 문서화, 학습을 진행하고 있다.

구현된 기능을 반복적으로 사용하는 데 문제가 없는지, 각 단계가 내가 의도한 방향으로 구현되었는지를 검증하는 과정이 필요하다. 또한 AI의 도움 없이도 가이드 문서만을 참고하여 스스로 시스템을 실행하고 운영할 수 있도록 문서화하는 작업 역시 프로젝트 구현만큼이나 중요하다고 생각한다.

그리고 반드시 거쳐야 한다고 생각하는 또 하나의 과정은 학습이다. 이번 학습 과정을 PKE 프로젝트 안의 또 다른 작은 프로젝트라고 일컬을 수 있을 만큼, 충분한 시간과 에너지를 투자하고자 한다.

프로젝트의 전체 구조와 파일별 역할, 설계 의도, 소스 코드 한 줄 한 줄의 의미와 실행 흐름, 그리고 그 안에 담긴 기술적 개념들을 이해하는 과정이 필요하다고 느꼈기 때문이다. AI의 지원을 통해 구현한 시스템을 나 자신의 기술적 지식과 역량으로 연결하는 것이 이번 코드 리뷰의 목적이다.
