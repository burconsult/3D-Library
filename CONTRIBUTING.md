# Extending 3D Library

Start from a task the [catalog](skills/3d-library/catalog.md) handles poorly. Keep one skill entry point. Add a guide under `skills/3d-library/references/<area>/<topic>/guide.md` for a distinct decision, or improve the closest existing one. Give it a concrete **Try it** example, an observable **Check** and a link to the primary source. Link each guide once from the catalog.

Write original explanations. For a new skill comparison, record the exact file, its Git blob ID and its relevance in [reviewed-sources.json](skills/3d-library/reviewed-sources.json) and link it in [sources.md](skills/3d-library/sources.md). Keep third-party scripts, credentials, projects and licensed assets outside the package. If a local helper changes, review its inputs, writes and failure modes. Update its entry in [sources.lock.json](skills/3d-library/sources.lock.json) using the reviewed file’s SHA-256.

Run both offline checks before committing the source.

```sh
python3 -B tools/check.py
python3 -B -m unittest discover -s tests -v
```

The checks verify local files, catalog coverage, source records and helper hashes. Tests use synthetic files and disposable Git checkouts. The checks do not fetch external links. Repeat the relevant [behavioural trial](evals/briefs.md) for changes to a workflow or script. Describe the versions, actual backend and any untested conditions. Keep generated models and test workspaces outside the installed skill.
