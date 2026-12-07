# Application & Web Design, Development and Deployment Portfolio

A collection of personal-interest projects covering application development, website design, frontend and backend implementation, deployment, hosting, and maintenance.

**A note about this portfolio:** I work on these projects out of personal interest and as a hobby in my spare time. Application and web development are not my core professional expertise or primary career specialization. I share selected experiments and projects here to explore ideas, learn, and document what I build.

## Projects

### Personal Application Projects

Application development projects and small software experiments will be documented here as they are added. These are personal learning and hobby projects, not a representation of my primary professional role.

### Personal Web Projects

#### [Personal Portfolio Website & Online CV](projects/personal-portfolio-website/README.md)

**Live website:** https://thnayem.github.io/  
**Source repository:** https://github.com/thnayem/thnayem.github.io

A responsive executive-style personal website featuring a professional portrait, online CV, experience, IT infrastructure and network operations capabilities, selected portfolios, credentials, and contact section. Built with HTML5, CSS3, JavaScript, and JSON-LD; published through GitHub Pages with SEO metadata, Open Graph preview metadata, mobile navigation, and print-friendly styling.

#### [Cocola Motor Works — cocolamotors.com](projects/cocola-motor-works/README.md)

**Project website:** https://cocolamotors.com  
**Isolated draft preview:** https://cocolamotors.com/cmw/

A static website case study documenting two separately maintained versions: the original Coming Soon page and a newer production-oriented homepage draft. Includes source, media path manifest, responsive design notes, Apache/cPanel deployment guidance, hosting troubleshooting, version history, and release checklists.

**Technology:** HTML5, CSS3, vanilla JavaScript, responsive layout, locally hosted video and images, Apache, cPanel-compatible hosting.

#### [Cocola Food Products](projects/cocola-food-products/README.md)

**Project website:** [https://cocolafood.com](https://cocolafood.com)  
**Isolated test path:** [https://cocolafood.com/testnew/](https://cocolafood.com/testnew/)

A separately staged static website copy with deployment documentation, local asset structure, Apache configuration, and cPanel hosting guidance. The staging copy is isolated under `/testnew/`; the production root is intended to remain unchanged. The full deployment archive is maintained separately and is not included in this repository commit.

## Repository structure

```text
.
├── projects/
│   ├── personal-portfolio-website/
│   │   └── README.md
│   ├── cocola-motor-works/
│   │   ├── index.html
│   │   ├── assets/videos/
│   │   ├── production-draft/
│   │   │   ├── index.html
│   │   │   └── README.md
│   │   ├── deployment/
│   │   ├── documentation/
│   │   └── README.md
│   └── cocola-food-products/
│       ├── README.md
│       └── DEPLOYMENT.md
├── .github/
│   └── repository-security-policy.json
├── .gitignore
└── README.md
```

## Publication and security boundaries

Do not publish passwords, access tokens, private keys, hosting credentials, customer records, private server addresses, internal network configurations, production backups, or unpublished business information.

The security policy JSON in `.github/` is documentation only. It does not automatically configure GitHub permissions, branch protection, rulesets, or account security.

## Ownership and reuse

Project names, brand elements, and supplied media remain subject to their respective rights and permissions. Unless a separate license is explicitly provided by the rights holder, do not assume project-specific materials are licensed for reuse. Contact the repository owner before reusing them.

## Authorship and AI assistance

The repository owner is responsible for the project context, implementation decisions, technical work, and validation represented here. AI assistance has been used in a limited editorial role to improve wording and organize documentation. It is not a substitute for implementation, testing, or professional responsibility. Claims are limited to what the repository can demonstrate.
