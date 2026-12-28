# Pull Request

## Type of Change

- [ ] Add a new runner
- [ ] Fix or improve an existing runner
- [ ] Other (site, docs, tooling)

## Summary

<!-- Briefly describe what this PR changes and why. For a new runner, include the runner name and a short description of the character/animation. -->

## Checklist for Adding a Runner

<!-- Skip this section if this PR is not adding a new runner. -->

- [ ] I have read [CONTRIBUTING.md](../blob/main/CONTRIBUTING.md) and followed the steps described there.
- [ ] This PR adds exactly one runner.
- [ ] I have no other open PR that adds a runner. I will submit my next runner after this PR is merged or closed.
- [ ] The runner is my original work, or I hold the rights to it, and I consent to its distribution under this repository's license (Apache-2.0).
- [ ] The runner does NOT contain third-party intellectual property (e.g., Pokémon, Mario, or other copyrighted/trademarked characters).
- [ ] Files are placed at `runners/<runner-name>/` as `frames/`, `metadata.json`, and `preview.png`.
- [ ] All frames are PNG files in `frames/` named `<runner-name>-frame-<N>.png` (numbered from 0), between 2 and 30 frames, with a height of exactly 36px, a width between 10px and 100px, and all frames share the same size.
- [ ] The left and right margins are fully cropped in both `frames/` and `preview.png`, with every frame cropped to the same area.
- [ ] `frames/` contains only the frames — no `.DS_Store` or `._*` files.
- [ ] `metadata.json` contains the correct `author`, `displayName` (in all 10 languages), `type` (`monochrome` or `color`), and `tags`.
- [ ] `tags` only uses existing tags, or is empty if none fits. New tags are proposed in a separate PR.
- [ ] `preview.png` is an animated PNG (APNG), is the same size as the frames, animates correctly, and every frame has the same duration.
- [ ] `runners/manifest.json` includes the new runner name and stays sorted alphabetically.
