from pathlib import Path
import subprocess, re, zipfile, xml.etree.ElementTree as ET
import cairosvg
p=Path(__file__).resolve().parents[2]; assets=p/'public/images/content-versioning'; src=p/'architecture-assets/content-versioning'
assets.mkdir(parents=True, exist_ok=True)
# DOT is the reproducible rendering source; Mermaid preserves the portable logical representation.
figs=[('dual-versioning','Dual Versioning Architecture', '''flowchart TD
 A["Git Repository: Engine Commit"] --> M["Manifest"]
 B["Content Archive: Content Version"] --> M
 H["SHA-256 and Approval Evidence"] --> M
 M --> T["Traceability and Auditability"]''', '''A [label="Code Repository\\nEngine Commit",fillcolor="#19334f",fontcolor=white]; B [label="Content Archive\\nContent Version",fillcolor="#19334f",fontcolor=white]; H [label="SHA-256 & Approval\\nEvidence"]; M [label="Manifest\\nCommit · Version · Hash · Approval",fillcolor="#dce8f3"]; T [label="Traceability & Auditability"]; {rank=same; A; B; H;} A->M; B->M; H->M; M->T;'''),('lifecycle-state-machine','Content Lifecycle State Machine', '''stateDiagram-v2
 [*] --> Draft
 Draft --> InReview
 InReview --> Draft: Revision
 InReview --> Approved: Human review
 Approved --> Archived: Hash validation
 Approved --> InReview: Hash mismatch
 Archived --> Published: Verified publication
 Archived --> Archived: Publication failure
 Published --> Draft: New revision''','''D [label="Draft"]; I [label="In Review"]; A [label="Approved"]; C [label="Archived",fillcolor="#19334f",fontcolor=white]; P [label="Published",fillcolor="#dce8f3"]; D->I; I->D [label="Revision",constraint=false]; I->A [label="Human review"]; A->C [label="Hash validation"]; A->I [label="Hash mismatch",constraint=false]; C->P [label="Verified publication"]; C->C [label="Publication failure"]; P->D [label="New revision",constraint=false];'''),('immutable-snapshot','Immutable Snapshot & Change Detection','''flowchart TD
 A["Approved artifact"] --> H["Calculate SHA-256"]
 H --> V{"Matches approved hash?"}
 V -->|No| X["Stop and review"]
 V -->|Yes| C{"Matches latest snapshot?"}
 C -->|Yes| R["Reuse latest version"]
 C -->|No| N["Create next version"]
 N --> P["Preserve earlier snapshots"]''','''A [label="Approved artifact",fillcolor="#19334f",fontcolor=white]; H [label="Calculate SHA-256"]; V [label="Matches approved hash?",shape=diamond]; X [label="Stop & review",fillcolor="#f8e8e5"]; C [label="Matches latest snapshot?",shape=diamond]; R [label="Reuse latest version",fillcolor="#e3efe8"]; N [label="Create next version",fillcolor="#dce8f3"]; P [label="Preserve earlier snapshots"]; A->H->V; V->X [label="No"]; V->C [label="Yes"]; C->R [label="Yes"]; C->N [label="No"]; N->P; {rank=same; R; N;}'''),('atomic-archive','Atomic Archive Commit','''flowchart TD
 L["Acquire lock"] --> S["Staging directory"]
 S --> W["Write article, preview, manifest"]
 W --> F{"All writes succeeded?"}
 F -->|Yes| R["Rename to final version"]
 F -->|No| C["Abort and clean staging"]
 R --> U["Release lock"]
 C --> U''','''L [label="Acquire lock",fillcolor="#19334f",fontcolor=white]; S [label="Staging directory"]; W [label="Write article.html\\npreview.html · manifest.json"]; F [label="All writes succeeded?",shape=diamond]; R [label="Rename to final version",fillcolor="#e3efe8"]; C [label="Abort & clean staging",fillcolor="#f8e8e5"]; U [label="Release lock"]; L->S->W->F; F->R [label="Yes"]; F->C [label="No"]; R->U; C->U; {rank=same; R; C;}'''),('artifact-lineage','Artifact Lineage & Publication Events','''flowchart TD
 N["Notion source revision"] --> R["Renderer"]
 G["Engine commit and configuration"] --> R
 R --> B["Body HTML"]
 R --> P["Preview HTML"]
 B --> M["Snapshot manifest"]
 P --> M
 A["Approval evidence"] --> M
 M --> E["Publication event ledger"]
 E --> T["Tistory URL"]''','''N [label="Notion source revision"]; G [label="Engine commit & configuration"]; R [label="Renderer",fillcolor="#19334f",fontcolor=white]; B [label="Body HTML"]; P [label="Preview HTML"]; A [label="Approval evidence"]; M [label="Snapshot manifest",fillcolor="#dce8f3"]; E [label="Publication event ledger",style="rounded,dashed,filled"]; T [label="Tistory URL",style="rounded,dashed,filled"]; {rank=same; N; G;} N->R; G->R; R->B; R->P; {rank=same; B; P; A;} B->M; P->M; A->M; M->E [style=dashed]; E->T [style=dashed];''')]
from xml.sax.saxutils import escape
for i,(slug,title,mmd,body) in enumerate(figs,1):
    if not (src/f'{slug}.mmd').exists():
        (src/f'{slug}.mmd').write_text(mmd+'\n',encoding='utf-8')
    dot='''digraph G { graph [bgcolor="transparent", pad="0.25", ranksep="0.38", nodesep="0.32", fontname="DejaVu Sans"]; node [shape=box,style="rounded,filled",fillcolor="#f3f6fa",color="#8da2b9",fontname="DejaVu Sans",fontsize=13,fontcolor="#19334f",margin="0.20,0.13"]; edge [color="#71869e",fontcolor="#426384",fontname="DejaVu Sans",fontsize=10,arrowsize=0.7]; '''+body+'}'
    if not (src/f'{slug}.dot').exists():
        (src/f'{slug}.dot').write_text(dot,encoding='utf-8')
    dot=(src/f'{slug}.dot').read_text(encoding='utf-8')
    raw=subprocess.check_output(['dot','-Tsvg'],input=dot.encode()).decode()
    root=ET.fromstring(raw); vb=list(map(float,root.attrib['viewBox'].split())); w,h=vb[2:]; W=900; scale=min(1.65, (W-72)/w); H=round(h*scale+154); x=(W-w*scale)/2
    inner=raw[raw.index('<g id='):raw.rindex('</svg>')]
    status='TARGET DESIGN' if i in (2,5) else 'ARCHITECTURE DESIGN'
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)}"><rect width="{W}" height="{H}" rx="14" fill="#ffffff"/><rect x="1" y="1" width="898" height="{H-2}" rx="14" fill="none" stroke="#c8d5e3"/><text x="32" y="31" font-family="DejaVu Sans" font-size="12" font-weight="bold" letter-spacing="1.7" fill="#54789f">SEOYEON LAB / {status}</text><text x="32" y="61" font-family="DejaVu Sans" font-size="22" font-weight="bold" fill="#19334f">Figure {i:02d}. {escape(title)}</text><path d="M32 76 H868" stroke="#dce5ee"/><g transform="translate({x:.2f},88) scale({scale:.4f})">{inner}</g><path d="M32 {H-51} H868" stroke="#dce5ee"/><text x="32" y="{H-29}" font-family="DejaVu Sans" font-size="12" fill="#426384">Personal Knowledge Engineering</text><text x="868" y="{H-29}" font-family="DejaVu Sans" font-size="11" text-anchor="end" fill="#426384">© 2026 Seoyeon Cho · All Rights Reserved</text></svg>'''
    out=assets/f'{slug}.svg';out.write_text(svg,encoding='utf-8'); ET.parse(out)
    cairosvg.svg2png(bytestring=svg.encode(),write_to=str(src/f'{slug}.png'),output_width=1800)
