# LegalService Template Implementation Guide

This guide explains how to customize and add the starter JSON-LD in [`schemas/legal-service.json`](../schemas/legal-service.json) to an attorney website.

The file is a starting point, not a complete schema for every legal practice. Confirm that each property describes the real business and the page where the markup is installed.

## 1. What this template describes

The template uses Schema.org's `LegalService` type. `LegalService` is a subtype of `LocalBusiness`, intended for a business that provides legal services, advice, or representation.

Reference: [Schema.org — LegalService](https://schema.org/LegalService).

This template describes the legal services business as an entity. It does not, by itself, fully describe an individual attorney, every practice-area page, or every office location. Those can be represented with appropriately related entities and separate templates where useful.

## 2. Customize the placeholder values

Before publishing, replace every example value with verified information:

| Property | What to enter | Implementation notes |
|---|---|---|
| `@context` | Keep `https://schema.org` | Identifies the vocabulary. |
| `@type` | Keep `LegalService` when accurate | Do not use this type for an individual attorney as a person. |
| `@id` | A stable, unique URL identifier for this business entity | The fragment (for example, `#legalservice`) need not be a separately published page. Keep it consistent wherever this same entity is referenced. |
| `name` | The real public-facing business name | Match the name used on the website and other authoritative business profiles. |
| `url` | The canonical homepage URL for the business | Use the preferred HTTPS URL. |
| `image` | A relevant, publicly accessible image URL | Use a real business/logo image that represents the entity. Remove the property if no suitable image is available; do not leave the placeholder. |
| `telephone` | A real business phone number | Use a number published for the business. |
| `email` | A real public business email address | Remove it if the business does not publish an email address. |
| `address` | The actual business postal address | Use a `PostalAddress` object. Do not invent an address or use a mailing address as an office location unless it is represented accurately. |
| `areaServed` | Real locations where the business provides services | Use accurate city, county, state, or other suitable place values. Do not list every city merely to target searches. |
| `sameAs` | Official profiles that unambiguously identify the same business | Include only active, genuine profiles. Remove the property or an unused entry if none apply. |

The `address` object uses these common `PostalAddress` properties:

- `streetAddress`: street address and suite/unit, if applicable.
- `addressLocality`: city or locality.
- `addressRegion`: state or region.
- `postalCode`: postal or ZIP code.
- `addressCountry`: country name or recognized country code.

Only publish address details that are accurate and appropriate for public display. If the business has multiple offices, do not combine several addresses into one `PostalAddress`; model each genuine location accurately.

## 3. Optional properties and accurate data

Schema.org defines properties and their expected value types; it does not mean every possible property must be populated. Keep the markup concise and factual.

- Remove optional properties that do not apply instead of retaining empty strings, fake values, or placeholders.
- Use a single string or a structured Schema.org place value for `areaServed`, as appropriate. The example uses structured `City` and `AdministrativeArea` values.
- Use only official profile URLs in `sameAs`. Do not add directories, unrelated profiles, or pages that refer to a different entity.
- Do not add ratings, reviews, awards, attorney credentials, office hours, or other claims unless they are genuine, current, and supported by the visible site content.
- Do not assume that a service-area business should publish a false street address. Follow the business's actual operating model and applicable platform guidance.

Schema.org reference: [LegalService properties](https://schema.org/LegalService) and [LocalBusiness properties](https://schema.org/LocalBusiness).

## 4. Add the JSON-LD to the relevant website page

Place the JSON-LD on a page that describes the legal services business, usually its homepage or an appropriate location page. The markup should describe content that users can verify on that page.

Wrap the JSON object in an HTML script element:

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LegalService",
  "@id": "https://www.example.com/#legalservice",
  "name": "Example Legal Services",
  "url": "https://www.example.com/"
}
</script>
```

This is a shortened illustration. Use the complete customized object from the template, not the example business details above.

### WordPress implementation

The exact steps depend on the active theme, plugins, and site setup:

1. Check whether the site's SEO or structured-data plugin already outputs a business/organization schema entity.
2. Avoid adding a second, conflicting business entity for the same office or organization.
3. If the existing plugin supports custom JSON-LD, use its documented field or custom-schema feature. Otherwise, use a suitable site-wide or page-specific code insertion method that outputs the script on the intended page.
4. Confirm that the script appears in the rendered page source and is not escaped as visible text.
5. Clear relevant caches and retest the public page.

Do not paste a second copy blindly into a theme or plugin if equivalent markup is already being generated. If an SEO plugin already outputs a business entity, it may be better to configure that entity rather than duplicate it.

## 5. Validate the implementation

Use more than one check. Each tool answers a different question.

### A. Check JSON syntax

Before adding the markup, confirm that the file is valid JSON:

- Property names and string values use double quotes.
- Commas separate properties, but there is no trailing comma after the final property.
- Braces and brackets are correctly paired.
- Comments are not included in JSON.

A JSON parser can confirm syntax, but it cannot determine whether the facts are true or whether the properties are appropriate.

### B. Check Schema.org vocabulary

Use the [Schema.org Validator](https://validator.schema.org/) to inspect the markup and identify vocabulary/type/property issues.

### C. Check Google's supported search features

Use the [Google Rich Results Test](https://search.google.com/test/rich-results) to test the live URL or a code snippet. This checks eligibility for Google-supported rich result features; it is not a general-purpose validator for every Schema.org type.

A `LegalService` entity may be valid Schema.org markup without qualifying for a dedicated Google rich result. A result that reports no eligible rich result does not, by itself, prove that the JSON-LD is invalid. Use the Schema.org Validator for vocabulary validation and the Rich Results Test for Google's supported features.

After deployment, use Search Console's URL Inspection and relevant enhancement reports where applicable to check how Google accesses and processes the page.

## 6. Quality and troubleshooting checklist

Before considering the implementation complete, confirm:

- [ ] All example names, URLs, phone numbers, emails, addresses, and image URLs have been replaced or removed.
- [ ] The entity represents the actual legal services business.
- [ ] The `@id` is stable and reused consistently when referring to this same entity.
- [ ] Address and service-area information are accurate.
- [ ] Social profile URLs belong to the same business.
- [ ] The marked-up information is consistent with visible page content.
- [ ] No duplicate or contradictory business entity is being output by another plugin or theme.
- [ ] The JSON parses successfully.
- [ ] The Schema.org Validator has been reviewed.
- [ ] Google's Rich Results Test has been reviewed for any supported features.
- [ ] The live page is publicly accessible to crawlers where search visibility is intended.

Common issues:

| Issue | What to check |
|---|---|
| JSON parse error | Quotes, commas, braces, brackets, and trailing commas. |
| Placeholder data appears in output | Search the rendered source for `example.com`, `Example`, and placeholder phone/address values. |
| Duplicate business entities | Inspect all schema output from the theme, SEO plugin, and custom code. |
| Validator warnings | Review the expected property type and confirm the value matches it. |
| Rich Results Test finds no eligible feature | Check Google's current supported-feature documentation; Schema.org validity and Google rich-result eligibility are different checks. |
| Markup differs from page content | Correct the JSON-LD or the visible page so both accurately describe the same business. |

## 7. Important limitations

Structured data helps search engines interpret page information. It does not guarantee rankings, rich results, increased traffic, or leads. Google may choose not to show a rich result even when markup is technically valid and eligible.

Do not use this template to create fictitious businesses, locations, attorney relationships, reviews, ratings, or credentials. The website owner and implementer are responsible for verifying the facts and reviewing current platform documentation.

## 8. Official references

- [Schema.org — LegalService](https://schema.org/LegalService)
- [Schema.org — LocalBusiness](https://schema.org/LocalBusiness)
- [Google Search Central — Introduction to structured data](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)
- [Google Search Central — General structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
- [Google Search Central — Structured data features supported by Google](https://developers.google.com/search/docs/appearance/structured-data/search-gallery)
- [Schema.org Validator](https://validator.schema.org/)
- [Google Rich Results Test](https://search.google.com/test/rich-results)
