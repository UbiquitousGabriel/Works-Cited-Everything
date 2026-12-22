# Works Cited: Everything

A bibliography that tries to cite the entire internet, by Gabriel A. Aguilar.

AI models are trained on more of the web and the library than anyone can list. This page is an earnest, if cheeky, answer: an endless, shuffled crawl of domain names and books that could have been a source.

**Live site:** https://ubiquitousgabriel.github.io/Works-Cited-Everything/

## How it works

| File | What it does |
| --- | --- |
| `index.html` | The whole site: crawl, search, day/night flower, artist statement |
| `data/domains.csv` | Stored domains, one per line |
| `data/books.csv` | Stored books: author, title, year |
| `scripts/update_domains.py` | Adds new domains and removes blocklisted ones |
| `.github/workflows/site.yml` | Runs the script every day, then deploys the site |

While someone watches, the page also pulls live names from random Wikipedia articles (the sites they cite) and Open Library's catalog. If those are unreachable, it uses the stored lists.

## Search

Visitors can look for their name, book or website and send the result into the scroll. It checks the stored lists, then free services that need no key: Open Library, Crossref and Wikipedia for names and titles, and Google's public DNS for web addresses. "Ask to join for good" opens a pre-filled GitHub issue.

## Setup

In **Settings → Pages**, set **Source** to **GitHub Actions**. To add domains right away, open the **Actions** tab, choose "Update list and deploy site" and press **Run workflow**.

To change how many domains are added each day, edit `2000` in `scripts/update_domains.py`.

## Sources and credits

- Domains: [Tranco](https://tranco-list.eu/), [OpenDNS public domain lists](https://github.com/opendns/public-domain-lists), [zer0h/top-1000000-domains](https://github.com/zer0h/top-1000000-domains)
- Books: [goodbooks-10k](https://github.com/zygmuntz/goodbooks-10k) by Zygmunt Zając, CC BY-SA 4.0. `data/books.csv` is reformatted from it and shares that license.
- Filtering: [StevenBlack/hosts](https://github.com/StevenBlack/hosts), [The Block List Project](https://github.com/blocklistproject/Lists)
- Built with Claude
