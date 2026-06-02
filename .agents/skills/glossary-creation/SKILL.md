---
name: glossary-creation
description: Create or maintain docs/glossary.md with canonical Japanese and English technical terms, notation rules, and chapter-specific usage notes.
---

# Glossary Creation

Use this skill when creating or updating `docs/glossary.md`.

## Glossary Format

```markdown
# Glossary

| Japanese | English | First-use notation | Notes |
|---|---|---|---|
| 依存性注入 | Dependency Injection | 依存性注入（Dependency Injection） | Use DI only after first use |
```

## Rules

- Prefer the term used by official documentation when the book explains a vendor feature.
- Keep abbreviations consistent.
- Record spelling and capitalization.
- Add notes for terms that are easy to confuse.
- Update the glossary when review finds inconsistent usage.
