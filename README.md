# App, Web Design, Development & Deployment Portfolio

A practical website delivery portfolio featuring a client-approved static website project, frontend implementation notes, hosting deployment guidance, validation checklists, and ongoing maintenance practices.

This repository demonstrates a complete small-website workflow: understanding the page scope, implementing a responsive interface, organizing assets, preparing a hosting release, validating the deployment, and documenting handover.

## Featured project

### Cocola Motor Works — Coming Soon Website

A branded static landing page built with semantic HTML and custom CSS, featuring a full-width video banner, responsive content sections, brand styling, and a lightweight hosting footprint.

- **Project type:** Static business landing page
- **Frontend:** HTML5, CSS3
- **Media:** Locally hosted MP4 banner
- **Hosting target:** Apache / cPanel-compatible shared hosting
- **Deployment model:** File-based deployment to a web document root
- **JavaScript framework:** None required for the current page

See [the project case study](projects/cocola-motor-works/README.md) for scope, implementation decisions, validation points, and limitations.

## Repository structure

```text
.
├── index.html
├── assets/
│   └── videos/
│       └── motors-banner.mp4
├── deployment/
│   └── apache-rewrite-rules.example
├── documentation/
│   ├── deployment-guide.md
│   ├── implementation-and-operations-demo.md
│   ├── design-and-development.md
│   ├── responsive-testing-checklist.md
│   ├── website-launch-checklist.md
│   └── website-maintenance.md
├── projects/
│   └── cocola-motor-works/
│       └── README.md
├── .github/
│   └── repository-security-policy.json
├── .gitignore
└── README.md
```

## Run locally

No build step or package installation is required.

1. Clone or download the repository.
2. Open the project directory in a terminal.
3. Start a local static web server, for example:

   ```bash
   python -m http.server 8000
   ```

4. Visit `http://localhost:8000` in a browser.

Opening `index.html` directly may work, but using a local HTTP server gives a more representative test of media and relative asset paths.

## Delivery workflow covered

1. Confirm requirements, page content, brand assets, and approval scope.
2. Implement the page structure, styling, and responsive behavior.
3. Organize and optimize local assets.
4. Test layout, links, media loading, accessibility basics, and browser behavior.
5. Prepare the hosting document root and release backup.
6. Deploy the approved files to Apache / cPanel hosting.
7. Validate HTTPS, redirects, page rendering, and media requests.
8. Record the release, rollback method, ownership, and handover notes.

## Documentation

| Document | Purpose |
|---|---|
| [Project case study](projects/cocola-motor-works/README.md) | Project scope, approach, deliverables, and limitations |
| [Design and development](documentation/design-and-development.md) | HTML/CSS structure, responsive design, accessibility, and performance practices |
| [Responsive testing checklist](documentation/responsive-testing-checklist.md) | Practical viewport and browser checks |
| [Deployment guide](documentation/deployment-guide.md) | Apache / cPanel upload and validation |
| [Implementation and operations demo](documentation/implementation-and-operations-demo.md) | Release flow, troubleshooting, rollback, and handover |
| [Website launch checklist](documentation/website-launch-checklist.md) | Pre-release and post-release checks |
| [Website maintenance](documentation/website-maintenance.md) | Routine updates, backups, security, and operational ownership |

## Security and publication boundaries

This is a public-facing portfolio repository. It must not contain hosting credentials, private keys, API tokens, customer records, internal network details, private server addresses, production backups, or unpublished business information.

The included security policy JSON is documentation only. It does not automatically configure GitHub permissions, branch protection, rulesets, or account security.

## Project ownership and reuse

The Cocola Motor Works name, logo/brand elements, and supplied media remain subject to their respective rights and permissions. Unless a separate license is added by the rights holder, do not assume that brand assets or project materials are licensed for reuse. Contact the repository owner before reusing project-specific material.

## Authorship and AI assistance

The implementation decisions, technical work, practical testing, and project context are represented by the repository owner. AI assistance has been used in a limited editorial role to improve wording and organize documentation. It is not presented as a substitute for implementation, testing, or professional responsibility. Claims are intentionally limited to what the repository can demonstrate.
