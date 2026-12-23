# Attorney Schema Templates

Reusable Schema.org JSON-LD templates, implementation guidance, and validation examples for attorney websites.

## Overview

Attorney Schema Templates is an educational and practical resource for understanding and implementing structured data on attorney websites.

The repository currently includes a reusable `LegalService` starter template, solo-attorney and multi-practice examples, implementation documentation, and automated JSON checks. The examples help developers understand how structured data can describe a legal services business, associated attorneys, and practice-area services.

The templates are starting points. Every implementation must be customized to reflect the actual attorney, services, business details, and content published on the website.

## Project objectives

- Provide understandable JSON-LD examples for attorney websites.
- Demonstrate commonly used Schema.org types and properties.
- Encourage accurate, consistent business and attorney information.
- Support structured data testing and technical SEO education.
- Document implementation considerations and common mistakes.

## Available resources

| Resource | Purpose |
|---|---|
| `schemas/legal-service.json` | Reusable starter JSON-LD for a legal services business. |
| `docs/legal-service-implementation.md` | Guidance for customizing, implementing, and validating the LegalService template. |
| `examples/solo-attorney/` | Fictional example connecting a LegalService entity with one attorney Person entity. |
| `examples/multi-practice-attorney/` | Fictional example connecting a LegalService entity with multiple attorneys and practice-area Service entities. |
| `tests/test_json_files.py` | Automated checks for JSON parsing, Schema.org context, and top-level type or graph structure. |
| `.github/workflows/validate.yml` | GitHub Actions workflow that runs the automated JSON checks. |

## Repository structure

```text
attorney-schema-templates/
├── .github/
│   └── workflows/
│       └── validate.yml
├── docs/
│   └── legal-service-implementation.md
├── examples/
│   ├── multi-practice-attorney/
│   │   ├── README.md
│   │   └── legal-service.json
│   └── solo-attorney/
│       ├── README.md
│       └── legal-service.json
├── schemas/
│   └── legal-service.json
├── tests/
│   └── test_json_files.py
├── LICENSE
└── README.md
```

## Implementation format

The templates use JSON-LD, a format for expressing structured data using JSON. A JSON-LD object is typically added to a page inside an HTML script element:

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

This is a minimal illustration, not a complete production-ready implementation. Replace example information with accurate details before using structured data on a live website.

## Validation and quality standards

The project distinguishes between three validation stages:

1. **JSON validation:** Checks whether a document follows valid JSON syntax.
2. **Schema.org validation:** Checks whether the vocabulary and properties are appropriate for the intended structured data.
3. **Google eligibility testing:** Checks whether markup meets the requirements for a relevant Google search feature.

Passing one stage does not guarantee passing the others. Valid structured data does not guarantee enhanced search appearance, rankings, traffic, or leads.

The automated tests currently check JSON parsing, the top-level Schema.org context, and the presence of a top-level type or graph. They do not replace a full Schema.org vocabulary review, fact-checking, or Google eligibility testing. See the [implementation guide](docs/legal-service-implementation.md) for validation resources and workflow.

## Important implementation considerations

- Use only accurate and verifiable business information.
- Ensure structured data reflects visible website content.
- Avoid invented attorney credentials, addresses, reviews, and ratings.
- Do not add properties simply to target search features.
- Review current Schema.org and search engine documentation.
- Customize each template rather than copying it without review.
- Do not publish fictional example data unchanged.

## Intended audience

- Attorney website developers
- Technical SEO practitioners
- Web designers and WordPress developers
- Legal website maintainers
- Students learning Schema.org and JSON-LD

## Project status and roadmap

**Current status: Initial LegalService template and examples available.**

The repository currently provides the LegalService starter template, two implementation examples, an implementation guide, and basic automated JSON validation.

Potential future additions include standalone Attorney Person, practice-area Service, BreadcrumbList, and FAQPage examples, together with more comprehensive validation. These are planned improvements, not currently included templates. Any future FAQPage example will be documented in line with current search engine guidance and eligibility limitations.

## License

This project is licensed under the [MIT License](LICENSE).

The MIT License permits use, copying, modification, distribution, sublicensing, and sale of copies, subject to its terms and inclusion of the required copyright and permission notice. This includes commercial use.

## Contributions

Suggestions, corrections, documentation improvements, and technical feedback are welcome. Contributions should be accurate, properly documented, and consistent with the project's purpose. By submitting a contribution, you agree that it may be distributed under the repository's MIT License.

## Disclaimer

These templates are provided for educational and technical reference purposes only. They are not legal advice, SEO guarantees, or a substitute for reviewing current Schema.org and search engine documentation.

Website owners and developers are responsible for verifying the accuracy and suitability of their structured data implementations.

---

**Maintained by Attorney Web Lab**

Website: https://attorneyweblab.com/
