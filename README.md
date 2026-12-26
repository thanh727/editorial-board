# Editorial Board

Editorial Board 0.1.0 Open Beta is an independent Codex package with two
skills: `editorial-board` for separate review roles and `editorial-editor`
for a single editor. Both support compose, complete, revise, edit, review and
respond. The local request validator binds inputs to their source hashes and
preserves finding IDs across revisions. The package contains no paid service
dependency, expert database or private editorial material.

## Install

Use native Codex with local plugins and Python 3.11 or later. We test on
macOS. Windows native and Linux remain unverified. Verify the released ZIP
checksum, extract the archive into a permanent directory and run:

```sh
codex plugin marketplace add .
codex plugin add editorial-board@editorial-open-beta
```

Open a fresh session and select `$editorial-board:editorial-board` or
`$editorial-board:editorial-editor`. For use through SciRIC, keep the Core's
managed registration instead of adding another active copy.

For removal, use `codex plugin remove editorial-board@editorial-open-beta`.
For rollback, restore the previous release directory and reinstall through
its marketplace. Keep research sources and editorial work outside the plugin.

Run `python3 -B -m unittest discover -s tests -v` for the synthetic request
validation suite. Report issues with nonconfidential fixtures. First-party
content uses the [MIT License](LICENSE).
