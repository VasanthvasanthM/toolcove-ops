# toolcove-ops

Operating handbooks for the eighteen browser-tool sites, as PDFs.

They are generated rather than written by hand, so that figures quoted in them
— subdomain names, page counts, costs — come from one place and cannot drift
apart from each other.

## The handbooks

| File | What it answers |
| --- | --- |
| `docs/1-adverts-and-earning.pdf` | What AdSense requires before it will approve, the order things have to happen in, how to switch the ad slots on, what the money realistically looks like, and what to check weekly once it is running. |
| `docs/2-cloudflare-and-monitoring.pdf` | How a deploy actually happens, the settings every project uses, what to check and how often, the free-plan limits, and what to do when a build goes red or the site is wrong. |
| `docs/3-domain-ssl-and-renewal.pdf` | Buying `thetoolcove.com`, pointing it at Cloudflare, attaching a subdomain to each of the eighteen projects, what happens to certificates, and the one thing that genuinely expires. |

A fourth lives with the project it belongs to:
`ecommerce-margin-fba-calculator/docs/fee-review.pdf` — the annual marketplace
fee check, generated from that project's own fee tables.

## Rebuilding them

```bash
python scripts/build-ads.py
python scripts/build-cloudflare.py
python scripts/build-domain.py
```

Needs `reportlab`. `scripts/pdfkit.py` holds the shared page furniture and the
list of sites, so changing a subdomain in one place updates both documents that
mention it.

## Why PDFs are listed in .gitattributes

Git guesses text-or-binary from the first few kilobytes, and gets a PDF wrong:
it opens with readable object headers before any compressed stream. Left to the
heuristic, a fresh clone rewrote every LF inside one as CRLF and turned an
8,888-byte file into 9,012 bytes with a broken cross-reference table. It still
opened, because readers are forgiving — which is exactly why nobody would have
noticed. The extensions are named outright instead.
