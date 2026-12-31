# Vuln Lab

Intentionally vulnerable static site for testing OSM / Dalfox.

- Reflected DOM XSS: index.html?q=<payload> (innerHTML, unsanitized)
- Stored XSS: comment box (localStorage + innerHTML)

For authorized testing only. Never deploy this pattern in production.
