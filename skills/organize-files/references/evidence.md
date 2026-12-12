# Evidence and limits

Reviewed 2026-12-12. A local file review exposed ambiguous drawing revisions and failed trash operations. These observations informed detail checks and destination verification. They provide no estimate of sorting accuracy.

[OpenCV 5.0](https://docs.opencv.org/5.0/extra_modules/img_hash.html) documents candidate retrieval. [ImageMagick](https://legacy.imagemagick.org/script/compare.php/) explains unequal image sizes. Neither defines a universal removal threshold. [Python shutil](https://docs.python.org/3/library/shutil.html#shutil.move) describes potential overwrites and copy fallback, motivating exclusive destination checks.

Format checks, journaling and recovery are engineering recommendations. Local readers and restore capabilities vary. Inventory tests cannot establish semantic accuracy or end-to-end recovery.

## Organizing mixed folders

The Downloads trial produced thousands of metadata rows with a large unresolved backlog. That showed an agent could stop after inventory while the requested content review was still outstanding. It supports an explicit completion check, rather than a fixed runtime or sample size.

- [Composio File Organizer](https://github.com/ComposioHQ/awesome-claude-skills/blob/master/file-organizer/SKILL.md) describes scope, context, duplicate review and a proposed structure. Its workflow leaves the depth of content inspection open. We adopted the idea of a separate scope and planning pass, with evidence required for each decision in a content review.
- [seb1n File Organization](https://github.com/seb1n/awesome-ai-agent-skills/blob/main/productivity-and-workflow/file-organization/SKILL.md) uses source-to-destination mappings, configurable rules and a manifest. We adopted the mapping concept and require an explicit rule-only scope for metadata decisions.
- [prasad-nimbalkar File Organizer](https://github.com/prasad-nimbalkar/claude-agent-skills/blob/main/skills/file-organizer/SKILL.md) demonstrates previews and names collision and recursion issues. Our design checks plan coverage before handoff and streams duplicate hashes. The preview format does not establish safety on its own.

These are workflow comparisons, based on the GitHub skill documents examined on 2026-12-12. No external text, scripts or templates were incorporated. The plan checker validates records and cross-references. It cannot verify the agent's semantic judgment or replace filesystem preflight. There is no comparative evidence that this workflow improves classification accuracy or token usage.

### Validation

The original inventory regression suite and the plan checker CLI tests exercise scope, replacement detection, incomplete coverage, metadata-only decisions, retained copies and destination collisions. A manual read-only trial on six synthetic files used local text inspection, byte comparison and an archive listing. It distinguished a mislabeled guide from an invoice, retained both CSV revisions, routed around an occupied target and recorded an invalid archive as blocked. The inventory matched after the trial. This exercises the dry-run handoff in one small fixture. Automated discovery, semantic performance at scale and mutation and restore workflows remain untested.
