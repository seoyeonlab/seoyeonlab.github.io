# PKE dashboard v0.1

Copy the two files under src/ into the existing public Astro repository, preserving their relative paths. No dependencies or existing files are replaced. The original BaseLayout is reused. On the existing Projects page, within the section id="engine", add the following link and replace the outdated Current scope paragraph with the new text:

```astro
<p>Current scope: the first human-assisted end-to-end publication is complete. Full publication automation remains planned.</p>
<p><a href="/projects/personal-knowledge-engineering/">View engineering dashboard →</a></p>
```

Check the actual file before editing. Run npm.cmd run build, confirm dist/projects/personal-knowledge-engineering/index.html exists, review changes, commit, push, and run the existing manual Deploy workflow. Update src/data/pke-status.json when new verified results are available. Metrics are reviewed snapshots, not live telemetry. No private engine source, secrets or unpublished documents should be copied into this public repository.

## 2026-12-17 업데이트

기존 Astro 사이트에 위 두 파일을 적용한다. v0.9 수치는 회귀 테스트 및 실제 사용자 실행 확인을 반영한다. v1.0 후보는 통합 테스트 결과이며 사용자 환경의 발행 리허설이 남아 있다.
