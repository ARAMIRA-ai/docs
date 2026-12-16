# ARAMIRA.ai technical documentation workspace

This folder is the source of the ARAMIRA.ai documentation website and of the
guides sent to early and beta users.

## Layout

```
docs/   (~/Workspace/aramira/docs, next to the website in ../web)
├── README.md            this file (internal, not published)
├── OPEN-QUESTIONS.md    facts still to confirm (internal, not published)
├── mkdocs.yml           site navigation, usable by MkDocs as-is
├── INPUTS/              raw material from Ales; never edited
└── docs/                the published pages, one Markdown file per page
    ├── index.md
    ├── install/         getting the virtual machine running
    │   ├── index.md         overview, requirements, choose a platform
    │   ├── download.md      download and check the checksum
    │   ├── virtualbox.md
    │   ├── proxmox.md
    │   └── azure.md
    ├── first-run/       what happens after the VM boots
    │   ├── setup.md         administrator setup, then users
    │   └── network-and-names.md
    └── reference/
        ├── network.md
        └── troubleshooting.md
```

Only `docs/` is published. Everything else stays internal.

Email templates (beta welcome, invites) are NOT kept here: they live in
`~/Workspace/aramira/Claude/Email templates/`, outside any repository.
`exports/` (generated PDFs) is not committed either.

## Build and publish

The site is published under the website, at https://www.aramira.ai/docs/
(preprod: https://nwww.aramira.ai/docs/). `site_url` in `mkdocs.yml` sets that
base path.

```sh
pip install -r requirements.txt
mkdocs serve          # local preview on http://127.0.0.1:8000/docs/
mkdocs build          # static site in site/ (not committed)
```

`.gitlab-ci.yml` builds `site/` and rsyncs it into the `docs/` subfolder of the
website's web root (`/yarn-builder-shared/site-nwww-aramira/docs` on the default
branch, `site-www-aramira/docs` on `production`). The website's own deploy
(`../web/.gitlab-ci.yml`) excludes `/docs/` from its `--delete-after`, so the
two deploy independently.

## Adding a new input

1. Drop the raw file into `INPUTS/`.
2. Decide which section it belongs to (`install/`, `first-run/`, `reference/`,
   or a new top-level section such as `administration/` or `integrations/`).
3. Write the refined page under `docs/<section>/`, add it to `nav` in
   `mkdocs.yml`, and link it from the section's `index.md` if it has one.
4. Facts the input leaves open go to `OPEN-QUESTIONS.md`, and into the page as
   an HTML comment `<!-- TODO: ... -->` so they are invisible on the site but
   easy to find (`grep -rn TODO docs/`).

## Writing conventions

- Every page starts with YAML front matter: `title` and a one-line
  `description`.
- Plain CommonMark plus GitHub-style tables and fenced code blocks. Callouts use
  blockquotes that start with **Note**, **Important** or **Warning**, so they
  render on any static site generator and in an email.
- Address the reader as "you". Sentence-case headings.
- Commands are copy-pasteable. Values the reader must choose are shell
  variables set once at the top of the page (`VMID=900`), not `<angle>`
  placeholders inside commands.
- Product facts (image size, firmware, default resources) live in one place,
  `docs/install/index.md`, and other pages link to it.
- Links between pages are relative (`../first-run/setup.md`).

## Sending a guide to a beta user

The pages are standalone Markdown. To send one by email or as a PDF, render it
(for example `pandoc docs/install/proxmox.md -o proxmox.pdf`) and resolve any
`TODO` comments first.
