# Leads for Russian market data

These are leads, with access, cost, license, endpoints and limits to verify for the actual task. Use authorized web retrieval or local interpretation. Respect service restrictions, sign-in gates, CAPTCHAs and Retry-After. A sequential file workflow is possible without history or subagent APIs. Do not promise zero model quota usage.

- **Yandex Wordstat**: check official access requirements; Yandex ID may be needed. Consider [Bukvarix](https://api.bukvarix.com/v1/keywords/?q=<фраза>) for trend or volume leads. Check method and access before comparing any broad-match counts with Wordstat.
- **Google Trends**: use the Explore interface and its CSV export within the ordinary site session. The prior route compared up to five terms with geo=RU, using the Explore response and the widget token for the CSV export. Check current availability, common time window, historical weekly coverage (previously from 2004), and service terms. Respect 429/Retry-After. The normalized 0–100 series and related queries do not measure absolute volume.
- **hh.ru**: compare quoted terms using [vacancy search](https://hh.ru/search/vacancy?text=%22фраза%22), for example «системное мышление» and «критическое». Read the actual search count and note query semantics.
- **Stepik**: check the [course catalog API](https://stepik.org/api/catalog/courses?query=<тема>) for learners and course promo pages for listed prices.
- **Telegram**: check public pages at `https://t.me/s/<channel>` for visible audience counts and `tgstat.ru` for relevant channels.
- **Books and online schools**: check LitRes pages for ratings and reviews and course pages for schema.org Offer prices. Use only accessible pages and mark an unavailable figure «не найдено».

Record the source and measurement date for each changing figure.
