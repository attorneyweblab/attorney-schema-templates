# Solo Attorney Example: LegalService

This folder contains a fictional example showing how the reusable LegalService template can be adapted for a solo attorney website.

**All names, contact details, website URLs, and street-address details in this example are sample data. They do not identify a real attorney or legal practice.** Do not publish this example unchanged.

## Files

- [`legal-service.json`](./legal-service.json) — JSON-LD example using a `LegalService` entity and a related `Person` entity.

## What the example demonstrates

The JSON-LD uses an `@graph` to describe two related entities:

1. **LegalService** — the fictional solo practice, with its public name, website, phone, email, postal address, and service area.
2. **Person** — the fictional attorney, identified separately and connected to the practice through `employee` and `worksFor`.

The two entities reference each other using stable `@id` values. This makes the relationship explicit without repeating the attorney's details inside the business entity.

## Before adapting this example

Replace or remove every sample value:

| Sample field | Required action |
|---|---|
| Business name | Use the actual public-facing practice name. |
| Website and entity IDs | Replace `example.com` URLs with the canonical URLs for the real website and keep entity IDs consistent across pages. |
| Phone and email | Use contact details published by the practice. |
| Postal address | Use the real public business address only when appropriate to publish. |
| Service area | List only places the attorney genuinely serves. |
| Attorney name and profile URL | Use the real attorney's name and a relevant profile page. |
| Job title | Use an accurate professional title. Do not imply a credential or role the person does not hold. |

If a property is not applicable or the information is not publicly available, remove it rather than leaving a placeholder or inventing a value.

## Where to use it

This is an illustrative starting point for a solo attorney practice's homepage or another page that clearly describes the practice. Ensure the business and attorney information represented in the markup is also supported by visible website content.

Before adding it, inspect the site's existing SEO plugin, theme, and custom code for business and person schema. Configure or extend the existing entities where possible instead of outputting duplicate or conflicting entities.

## Validation

1. Confirm the file parses as valid JSON.
2. Test the JSON-LD with the [Schema.org Validator](https://validator.schema.org/).
3. If testing a live page for Google-supported search features, use the [Google Rich Results Test](https://search.google.com/test/rich-results). A valid `LegalService` entity does not guarantee eligibility for a dedicated rich result.
4. Compare every value against the visible website and verified business information.

See the [LegalService implementation guide](../../docs/legal-service-implementation.md) for additional customization, WordPress, and validation guidance.

## Important

This is educational sample data, not a real attorney listing, endorsement, or production-ready implementation. Structured data does not guarantee rankings, rich results, traffic, or client inquiries.
