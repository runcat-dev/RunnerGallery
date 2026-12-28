# Contributing to Runner Gallery

Thank you for your interest in sharing your custom runner!
This repository distributes custom runner resources for [RunCat Neo](https://runcat-dev.github.io/RunCatNeo/), browsable at <https://runcat-dev.github.io/RunnerGallery/>.

## A Curated Collection

Runner Gallery is a curated collection, and we want every runner in it to bring something different.
Please browse the [gallery](https://runcat-dev.github.io/RunnerGallery/) and the [open Pull Requests](https://github.com/runcat-dev/RunnerGallery/pulls) before you start drawing.

- A runner that is nearly identical to an existing one, such as a recolor or a minor variation, will not be accepted.
- If several similar runners are submitted, we accept at most one of them, even if they are all by the same author.

There are two reasons for this:

- **Variety**: accepting near-duplicates would open the door to long rows of runners that differ only in color.
- **Repository size**: the gallery is managed in a Git repository rather than a database, and every runner adds many frame images to it. We do not have room for large numbers of similar runners.

Some runners revived from classic RunCat, such as Golden Cat and Flash Cat, do resemble other runners.
They are an exception, made for people who had purchased them in the classic app, and not a precedent for new submissions.

### How Runners Are Selected

Meeting the requirements in this document is necessary, but it does not guarantee acceptance.
The maintainer makes the final decision on every runner, and personal taste is part of that decision.

Above all, a good runner is simple, recognizable at a glance, and has a touch of humor.

#### What Makes a Good Runner

- **The feel of RunCat**: a playful, simplified drawing made of flat shapes.
- **Smooth outlines**: draw with anti-aliasing so that edges look smooth. The exception is a runner whose concept itself is pixel art, such as Alien Wave.
- **A recognizable motif**: it should be clear what the runner is and what is happening, even at menu bar size.
- **Convincing motion**: a running character should really look like it is running, and a flying one like it is flying. However simplified the character is, its legs should take turns stepping forward, or its wings should flap smoothly, without breaking anywhere in the loop.
- **A distinctive idea**: a simple motif without a twist, such as a bouncing ball, is usually declined.
- **Economy of frames**: the motion should come across in as few frames as possible. People are surprisingly good at filling in the gaps between frames, and the maintainer has always treated finding the bare minimum as a kind of sport.

#### Reference Runners

These four runners show what to aim for in each kind of runner.
They are here to study, not to copy.

| Preview | Runner | Kind | What to learn from it |
| --- | --- | --- | --- |
| <img src="images/references/beagle.png" alt="Beagle animation" height="48"> | Beagle (9 frames) | Animal | It moves forward smoothly even with a small number of frames. |
| <img src="images/references/book.png" alt="Book animation" height="48"> | Book (8 frames) | Object | You can tell what is happening even at a small size, and what the motif is no matter which frame you stop at. |
| <img src="images/references/metal-guitarist.png" alt="Metal Guitarist animation" height="48"> | Metal Guitarist (12 frames) | Human | A plain stick figure is fine, but a figure whose occupation or personality comes across is even better. |
| <img src="images/references/alien-wave.png" alt="Alien Wave animation" height="48"> | Alien Wave (30 frames) | Story | An exciting story makes you want to watch the loop again and again. |

#### What Raises the Bar

- **Many frames**: the more frames a runner has, the more outstanding it needs to be. RunCat Neo keeps every frame in memory at all times, and this repository has to store every image, so a high frame count has to be worth its cost.
- **Color**: color runners face a higher bar than monochrome ones, because monochrome runners blend into the menu bar. A few flat colors suit RunCat better than gradients, realistic shading, or a 3D-rendered look, and it helps if the runner still works when it is displayed in monochrome. A color runner with many frames is accepted only when it is truly exceptional.

The bar has also risen as the gallery has grown and submissions have increased.
Some existing runners were accepted when there were far fewer submissions, and might not be accepted today.
An existing runner is therefore not a precedent for accepting a new one.

### Ask First If You Are Unsure

Please open a [Runner Request](https://github.com/runcat-dev/RunnerGallery/issues/new?template=runner-request.yml) before a Pull Request if:

- You are not sure whether your runner would be accepted.
- You have an idea but have not made the animation yet.

A short description is enough, and a rough sketch helps.
It is hard to turn down a runner that someone has already put work into, so the maintainer would much rather talk about the idea first.
A positive reply is not a promise of acceptance, because the final decision depends on the finished animation.

## How to Add a Runner

### 1. Choose a runner name

Use a lowercase, hyphen-separated name (e.g., `welsh-corgi`). This name is used for the directory and file names.

### 2. Prepare the files

Place the following files in `runners/<runner-name>/`:

```
runners/
└── <runner-name>/
    ├── frames/
    │   ├── <runner-name>-frame-0.png
    │   ├── <runner-name>-frame-1.png
    │   └── ...
    ├── metadata.json
    └── preview.png
```

#### `frames/`

The animation frames, committed as individual PNG files.
Do not zip them; the gallery builds the downloadable zip from these files and `metadata.json` (see [Download Format](#download-format)).

Frame requirements:

- Format: PNG, not interlaced
- File name: `<runner-name>-frame-<N>.png`, numbered consecutively from `0`
- Count: between 2 and 30 frames (the more frames, the [higher the bar](#how-runners-are-selected))
- Height: exactly 36px
- Width: between 10px and 100px
- All frames must have the same size
- No empty margin on the left or right (see [Cropping the margins](#cropping-the-margins))
- Use as much of the 36px height as the motion allows
- A transparent background is recommended
- `frames/` must contain nothing but the frames — no Finder-generated files such as `.DS_Store` or `._*`

##### Cropping the margins

Menu bar space is precious, and RunCat Neo already adds its own padding around a runner.
Crop the left and right margins completely, in both `frames/` and `preview.png`.

Do not crop each frame to its own drawing, because the frames would end up with different widths and the runner would shake from side to side.
Instead, overlay all the frames, find the area that covers the drawing in every one of them, and crop every frame to that same area.
A single frame may still have empty space beside the drawing, as long as another frame uses that space.

#### `metadata.json`

```json
{
  "author": "Your Name (YourGitHubID)",
  "displayName": {
    "en": "Rabbit",
    "de": "Kaninchen",
    "es": "Conejo",
    "fr": "Lapin",
    "ja": "ウサギ",
    "ko": "토끼",
    "ru": "Кролик",
    "vi": "Thỏ",
    "zh-Hans": "兔子",
    "zh-Hant": "兔子"
  },
  "type": "monochrome",
  "tags": ["animal"]
}
```

`displayName` is the runner's name in every language the gallery supports, keyed by language code.
All ten languages are required: `en`, `de`, `es`, `fr`, `ja`, `ko`, `ru`, `vi`, `zh-Hans`, and `zh-Hant`.
If you are not fluent in some of them, a machine translation is fine.

`type` must be one of:

- `monochrome` — grayscale or single-color runners
- `color` — runners that use more than one hue

`tags` is a list of tags, chosen from this closed set:

| tag | meaning |
|---|---|
| `animal` | Real animals, including extinct ones and anthropomorphized ones |
| `dog` | Dogs. Requires `animal` as well |
| `human` | People, human-shaped figures, and human body parts |
| `fantasy` | Beings that do not exist in reality: ghosts, aliens, monsters, and objects or celestial bodies with a face or limbs |
| `object` | Inanimate objects without a face or limbs, tools, geometric shapes |
| `mechanism` | Moving mechanical devices. Requires `object` as well |
| `fitness` | Exercise or workout-themed runners |

Guidelines:

- A runner PR may only use tags from the table above. If nothing fits, use an empty array `[]`.
- Choose one of `animal`, `human`, `fantasy`, or `object` based on the main subject. Combine them only when the runner has two equally prominent subjects, such as a reindeer pulling a sleigh.
- Real objects shaped like an animal, such as a rubber duck, receive `object`.
- Prefer fewer tags when unsure. Extra tags can always be added later.
- A new tag must be proposed in its own PR, separate from any runner PR. That PR updates this table, `KNOWN_TAGS` in both `.github/scripts/validate_runners.py` and `script.js`, and the tag's label for every language in `i18n.js`.

#### `preview.png`

An animated PNG (APNG) used for the gallery preview:

- Format: APNG, not interlaced (a static PNG will not animate in the gallery)
- Size: the same as the frames, with the same margins cropped
- Frame duration: the same for every frame

RunCat Neo's APNG playback requires evenly timed frames.
To hold a pose longer, repeat the same frame instead of giving it a longer duration.
Some tools merge repeated frames into one longer frame when exporting, so check the exported file as well.

On macOS, we recommend creating `preview.png` with [Animated Image Maker](https://apps.apple.com/app/id1507246566), a free app by the maintainer of this repository.
It uses one duration for all frames and keeps repeated frames, so the exported APNG is always evenly timed.

### 3. Update the manifest

Add your runner name to `runners/manifest.json`. Keep the list sorted alphabetically. CI enforces this.

```json
{
  "runners": [
    "beagle",
    "your-runner-name"
  ]
}
```

Do not add a release date.
It is set automatically when your Pull Request is merged, and RunCat Neo uses it to announce new runners.

### 4. Check your runner locally

Every Pull Request is automatically checked: `frames/` must contain nothing but your frames, every image must be a genuine, fully decodable PNG, and the left and right margins must be cropped.
You can run exactly the same checks yourself before pushing, so that you do not have to wait for CI:

```sh
pip install -r .github/scripts/requirements.txt
python3 .github/scripts/validate_runners.py --all
```

Anything it reports tells you which file is at fault and what to change.

### 5. Open a Pull Request

Add only one runner per Pull Request.
A Pull Request that bundles multiple runners cannot be reviewed and will be closed.

Each person may have only one runner Pull Request open at a time, including drafts.
If you want to add several runners, wait until your current Pull Request is merged or closed before opening the next one.
Going through one review from start to finish shows you what the maintainer looks for, and you can apply it to your next runner.
Any additional runner Pull Requests opened in the meantime will be closed, but you are welcome to submit them again when their turn comes.

1. Fork this repository and create a branch.
2. Commit your runner files and the manifest change.
3. Open a Pull Request and fill in the template, including the checklist.

## Licensing and Originality

- By submitting a runner, you agree that it will be distributed under this repository's [Apache-2.0 license](LICENSE).
- The runner must be your original work, or you must hold the rights to it.
- Runners containing third-party intellectual property (e.g., Pokémon, Mario, or other copyrighted/trademarked characters) cannot be accepted, even as fan art.
- Classic RunCat runners are revived only by the maintainer, who adjusts every frame again before adding them to the gallery.
  Please do not submit them yourself; to ask for one, open a [Runner Request](https://github.com/runcat-dev/RunnerGallery/issues/new?template=runner-request.yml) instead.

## Download Format

The downloadable zips are not stored in this repository.
When `main` is deployed to GitHub Pages, `.github/scripts/build_site.py` builds `runners/<runner-name>/<runner-name>.zip` for every runner with the following layout:

```
<runner-name>.zip
├── metadata.json
└── frames/
    ├── <runner-name>-frame-0.png
    ├── <runner-name>-frame-1.png
    └── ...
```

- `metadata.json` is the runner's `metadata.json`, byte for byte, so an app importing the zip can read the localized `displayName` and the `type`.
- The frames play in ascending numeric order of `<N>`.

## Release Dates

The `runners/manifest.json` in this repository lists only runner names.
When `main` is deployed to GitHub Pages, `.github/scripts/build_site.py` publishes a manifest that also holds each runner's `releasedDate`:

```json
{
  "runners": [
    { "id": "beagle", "releasedDate": "2026-06-11T15:52:19Z" }
  ]
}
```

- `releasedDate` is when the runner's `metadata.json` landed on `main`, taken from the git history. For a Pull Request, that is when it was merged.
- RunCat Neo announces runners released since its last check, so merging a runner also announces it. To announce several runners together, merge their Pull Requests close together. RunCat Neo shows at most the five newest runners at a time, and the rest are not announced later.
- When renaming a runner, move its `preview.png` without changing its contents, in the same Pull Request. The runner then keeps its release date. If the image also changes, it counts as a new runner and is announced again.

## Previewing the Site Locally

The gallery page loads `runners/manifest.json` with `fetch()`, which does not work over `file://`.
Build the site and serve it from the `_site` directory instead:

```sh
python3 .github/scripts/build_site.py --preview
python3 -m http.server 8000 -d _site
```

`--preview` lets you build runners you have not committed yet by using the current time as their release date.
If your runner is not tracked by Git yet, run `git add -N runners/<runner-name>` first; otherwise its zip will not contain any frames.

Then open <http://localhost:8000/> in your browser.
