# Website Deployment & Hosting Operations Portfolio

A collection of selected website deployment, hosting configuration, asset-path correction, and live-server troubleshooting work.

**Scope clarification:** The Cocola Motor Works and Cocola Food Products websites were existing website files. My contribution was deploying those files to live hosting environments and handling server-side configuration, URL routing, media/asset paths, permissions, and related deployment troubleshooting. I am not claiming the original website design, UI/UX, or frontend/backend development as my work.

## Projects

### Personal Web Project

#### [Personal Portfolio Website & Online CV](projects/personal-portfolio-website/README.md)

**Live website:** https://thnayem.github.io/  
**Source repository:** https://github.com/thnayem/thnayem.github.io

My personal website and online CV, published through GitHub Pages.

### Website Deployment & Hosting Operations

#### [Cocola Motor Works — cocolamotors.com](projects/cocola-motor-works/README.md)

**Live website:** https://cocolamotors.com  
**Isolated deployment path:** https://cocolamotors.com/cmw/

Deployment and hosting-side configuration of existing website files in an isolated /cmw/ directory. Work included Apache .htaccess handling, media and asset path corrections, URL routing, redirects, and cPanel hosting troubleshooting.

#### [Cocola Food Products](projects/cocola-food-products/README.md)

**Live website:** https://cocolafood.com  
**Isolated test path:** https://cocolafood.com/testnew/

Deployment of an existing website package to the isolated /testnew/ path without replacing the production website root. Work included .htaccess configuration, media and asset-link corrections, file/folder permissions, and live-hosting troubleshooting.

## Repository structure

```text
.
├── projects/
│   ├── personal-portfolio-website/
│   │   └── README.md
│   ├── cocola-motor-works/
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

The security policy JSON in .github/ is documentation only. It does not automatically configure GitHub permissions, branch protection, rulesets, or account security.

## Ownership and reuse

Project names, brand elements, website content, and supplied media remain subject to their respective rights and permissions. Deployment work does not imply ownership or authorship of the original website design, code, or content. Do not assume project-specific materials are licensed for reuse.

## Authorship and AI assistance

The repository owner is responsible for the deployment activities and technical work represented here. AI assistance has been used in a limited editorial role to improve wording and organize documentation. Claims are limited to the work actually performed and documented.
