from pathlib import Path
required = ['README.md','PRD.md','spec.md','AGENTS.md','SESSION.md','CONTRIBUTING.md','SECURITY.md','docs/BACKLOG.md','docs/adr/0001-isolated-demo.md','docs/handoffs/README.md']
for name in required:
    p = Path(name)
    assert p.is_file() and p.read_text().strip(), f'Missing or empty: {name}'
print(f'{len(required)} required documents present and nonempty')
