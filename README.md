# copier_template

Minimal [copier](https://copier.readthedocs.io) template for a uv-based Python repo.

| Path | Behaviour on `copier update` |
|------|------------------------------|
| `tools/**` | Managed by the template - changes are applied |
| `pyproject.toml` | Rendered once, then never touched (`_skip_if_exists`) |
| `src/**`, `tests/**` | Only `.gitkeep` placeholders, never overwritten |

## Use

New repo:

```powershell
uvx copier copy gh:RichardTran1996/copier_template my-new-repo
```

Link an existing repo (commit your work first):

```powershell
uvx copier copy --overwrite --data project_name=my-project gh:RichardTran1996/copier_template .
```

Pull in template changes (the repo must be clean; tag a new template version first):

```powershell
uvx copier update --defaults
```

Copier resolves versions from git tags, so tag every template release (`git tag v0.2.0`).
