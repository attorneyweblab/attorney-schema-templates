# Attorney Schema Templates

Reusable Schema.org structured data templates and validation examples for attorney websites.

## Overview

Attorney Schema Templates is an educational and practical resource for understanding and implementing structured data on attorney websites.

The project provides reusable JSON-LD examples designed to help website developers, SEO practitioners, and technical website maintainers understand how structured data can describe legal services, attorneys, practice areas, and website navigation.

The templates are intended as starting points. Every implementation should be customized to reflect the actual attorney, services, business details, and content published on the website.

## Project Objectives

- Provide understandable JSON-LD examples for attorney websites.
- Demonstrate commonly used Schema.org types and properties.
- Encourage accurate, consistent business and attorney information.
- Support structured data testing and technical SEO education.
- Document implementation considerations and common mistakes.

## Planned Templates

| Template | Purpose |
|---|---|
| LegalService | Describes a legal services business. |
| Attorney Person | Represents an individual attorney. |
| Practice Area Service | Describes a specific legal service or practice area. |
| BreadcrumbList | Represents website navigation hierarchy. |
| FAQPage | Demonstrates FAQ structured data where applicable. |

## Planned Repository Structure

```text
attorney-schema-templates/
├── README.md
├── LICENSE
├── schemas/
│   ├── legal-service.json
│   ├── attorney-person.json
│   ├── practice-area-service.json
│   ├── breadcrumb-list.json
│   └── faq-page.json
├── examples/
│   ├── solo-attorney/
│   └── multi-practice-attorney/
├── tests/
└── .github/
    └── workflows/
        └── validate.yml
```

## Implementation

The templates will use JSON-LD, a format for expressing structured data using JSON.

Example structure:

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LegalService",
  "name": "Example Legal Services",
  "url": "https://example.com/"
}
</script>
```

This is a minimal illustrative example, not a complete production-ready implementation. Replace example information with accurate details before using structured data on a live website.

## Validation and Quality Standards

The project will distinguish between three important validation stages:

1. **JSON validation:** Checks whether the document follows valid JSON syntax.
2. **Schema.org validation:** Checks whether the vocabulary and properties are appropriate for the intended structured data.
3. **Google eligibility testing:** Checks whether markup meets the requirements for any relevant Google search feature.

Passing one stage does not guarantee passing the others. Valid structured data also does not guarantee enhanced search appearance or improved rankings.

## Important Implementation Considerations

- Use only accurate and verifiable business information.
- Ensure structured data reflects visible website content.
- Avoid invented attorney credentials, addresses, reviews, and ratings.
- Do not add properties simply to target search features.
- Review Google's current structured data guidelines before implementation.
- Customize each template rather than copying it without review.

## Intended Audience

- Attorney website developers
- Technical SEO practitioners
- Web designers
- WordPress developers
- Legal website maintainers
- Students learning Schema.org and JSON-LD

## Project Status

**Status: Initial documentation stage**

The repository structure, reusable templates, examples, and automated validation workflow are planned. Individual templates will be added and tested as development progresses.

## Licensing

The project is intended for educational and noncommercial use.

A noncommercial license will be added before reusable templates are released. Commercial use, redistribution for commercial purposes, or incorporation into paid services will require separate permission under the applicable license terms.

## Contributions

Suggestions, corrections, documentation improvements, and technical feedback are welcome.

Please ensure contributions are accurate, properly documented, and consistent with the project's educational and noncommercial purpose.

## Disclaimer

These templates are provided for educational and technical reference purposes only. They are not legal advice, SEO guarantees, or a substitute for reviewing current Schema.org and search engine documentation.

Website owners and developers are responsible for verifying the accuracy and suitability of their structured data implementations.

---

**Maintained by Attorney Web Lab**

Website: https://attorneyweblab.com/
