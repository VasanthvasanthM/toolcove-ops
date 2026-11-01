# -*- coding: utf-8 -*-
"""Handbook 2 — running the estate on Cloudflare Pages."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pdfkit import (H1, SUB, H2, H3, BODY, SMALL, CELL, CELLB, MONO,
                    doc, footer, table, note, steps, today, mm, SITES,
                    Paragraph, Spacer, PageBreak)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'docs', '2-cloudflare-and-monitoring.pdf')


def build():
    d = doc(OUT, 'Cloudflare Pages and monitoring',
            'Deploying, watching and fixing eighteen static sites')
    s = []

    s.append(Paragraph('Cloudflare Pages and monitoring', H1))
    s.append(Paragraph(
        'How the eighteen sites are deployed, what to check and when, and what '
        'to do when something breaks. Everything here is on the free plan and '
        'stays on the free plan. Updated %s.' % today(), SUB))

    # ------------------------------------------------------------------
    s.append(Paragraph('How a deploy actually happens', H2))
    s.append(Paragraph(
        'Each site is a Cloudflare Pages project connected to its own GitHub '
        'repository. Pushing to <font face="Courier">main</font> is the deploy: Cloudflare clones the '
        'repository, runs the build, and publishes the result. There is no '
        'upload step and nothing to click.', BODY))
    s.append(steps([
        'You push to <font face="Courier">main</font>, or I do.',
        'Cloudflare clones the repository and installs dependencies with '
        '<font face="Courier">npm clean-install</font>.',
        'It runs <font face="Courier">npm run build</font>, which empties the generated folders, '
        'compiles the stylesheet, and writes every page, the sitemap, '
        'robots.txt and the security headers.',
        'It publishes whatever the build left in the repository root, skipping '
        'the paths named in <font face="Courier">.assetsignore</font>.',
        'The new version is live worldwide within seconds of the build '
        'finishing. There is no cache to clear.',
    ]))

    s.append(Spacer(1, 6))
    s.append(note(
        '<b>The build is also the safety net.</b> Each project runs its own audit, '
        'and a failing audit fails the deploy. Broken links, a sitemap that '
        'disagrees with the pages, a missing translation, a security policy that '
        'contradicts itself, fee data over a year old — all of it stops the '
        'deploy rather than reaching the site. A red build is the system working.',
        'ok'))

    # ------------------------------------------------------------------
    s.append(Paragraph('Settings every project uses', H2))
    s.append(table([
        [Paragraph('Setting', CELLB), Paragraph('Value', CELLB), Paragraph('Why', CELLB)],
        [Paragraph('Framework preset', CELL), Paragraph('None', MONO),
         Paragraph('Letting it guess picks the wrong toolchain', CELL)],
        [Paragraph('Build command', CELL), Paragraph('npm run build', MONO),
         Paragraph('', CELL)],
        [Paragraph('Output directory', CELL), Paragraph('/', MONO),
         Paragraph('These build in place, so every page sits one segment deep '
                   'with no prefix to strip', CELL)],
        [Paragraph('Production branch', CELL), Paragraph('main', MONO),
         Paragraph('', CELL)],
        [Paragraph('NODE_VERSION', CELL), Paragraph('20', MONO),
         Paragraph('Cloudflare still starts new projects on an older Node. '
                   'This is the most common build failure.', CELL)],
        [Paragraph('SITE_URL', CELL), Paragraph('https://&lt;host&gt;', MONO),
         Paragraph('Writes every canonical tag, hreflang alternate and sitemap '
                   'entry. Wrong, and all of them point somewhere else.', CELL)],
        [Paragraph('GA4_ID', CELL), Paragraph('G-… (optional)', MONO),
         Paragraph('Unset means no analytics at all, honestly stated in the '
                   'privacy policy', CELL)],
        [Paragraph('ADSENSE_ID', CELL), Paragraph('ca-pub-… (optional)', MONO),
         Paragraph('Unset means no adverts and a stricter security policy', CELL)],
    ], [32 * mm, 40 * mm, 88 * mm]))

    s.append(Spacer(1, 5))
    s.append(note(
        '<b>Changing a variable changes nothing until you redeploy.</b> Cloudflare '
        'does not rebuild when you save a variable. Go to Deployments and retry '
        'the most recent one, and make sure it is the <i>most recent</i> — retrying '
        'an older deployment rebuilds that older code.'))

    s.append(PageBreak())

    # ------------------------------------------------------------------
    s.append(Paragraph('The eighteen projects', H2))
    rows = [[Paragraph('Project', CELLB), Paragraph('Planned subdomain', CELLB),
             Paragraph('Pages', CELLB)]]
    for name, sub, pages in SITES:
        rows.append([Paragraph(name, MONO),
                     Paragraph('%s.thetoolcove.com' % sub, MONO),
                     Paragraph('{:,}'.format(pages), CELL)])
    total = sum(p for _, _, p in SITES)
    rows.append([Paragraph('<b>Total</b>', CELL), Paragraph('', CELL),
                 Paragraph('<b>{:,}</b>'.format(total), CELL)])
    s.append(table(rows, [72 * mm, 62 * mm, 26 * mm]))

    # ------------------------------------------------------------------
    s.append(Paragraph('What to check, and how often', H2))
    s.append(table([
        [Paragraph('When', CELLB), Paragraph('Where', CELLB),
         Paragraph('What you are looking for', CELLB)],
        [Paragraph('<b>After any push</b><br/>2 min', CELL),
         Paragraph('Workers &amp; Pages &#8594; the project &#8594; Deployments', CELL),
         Paragraph('A green build. If it is red, open the log and read the last '
                   'twenty lines — the audits name the file and the problem.', CELL)],
        [Paragraph('<b>Weekly</b><br/>10 min', CELL),
         Paragraph('Search Console', CELL),
         Paragraph('Indexed page count rising, and the Pages report free of '
                   'errors. Coverage problems here are the ones that quietly '
                   'cost traffic.', CELL)],
        [Paragraph('<b>Weekly</b><br/>5 min', CELL),
         Paragraph('AdSense &#8594; Policy centre', CELL),
         Paragraph('Nothing flagged. Once adverts are live this is the check '
                   'that matters most, because a violation stops earnings '
                   'without an email.', CELL)],
        [Paragraph('<b>Monthly</b><br/>20 min', CELL),
         Paragraph('Analytics', CELL),
         Paragraph('Which sites and which pages get visitors. Two or three of '
                   'the eighteen will carry the rest; find out which.', CELL)],
        [Paragraph('<b>Monthly</b><br/>5 min', CELL),
         Paragraph('Cloudflare &#8594; each project', CELL),
         Paragraph('Requests and bandwidth, for interest only. The free plan has '
                   'no bandwidth limit and these sites are static.', CELL)],
        [Paragraph('<b>1 December</b><br/>30 min', CELL),
         Paragraph('Amazon selling-partner announcements', CELL),
         Paragraph('Next year’s marketplace fees, for the FBA calculator. See '
                   'its own fee-review document.', CELL)],
    ], [26 * mm, 46 * mm, 88 * mm]))

    # ------------------------------------------------------------------
    s.append(Paragraph('Free plan limits, and whether you will meet them', H2))
    s.append(table([
        [Paragraph('Limit', CELLB), Paragraph('Free plan', CELLB),
         Paragraph('Your position', CELLB)],
        [Paragraph('Bandwidth', CELL), Paragraph('Unlimited', CELL),
         Paragraph('Never an issue', CELL)],
        [Paragraph('Requests', CELL), Paragraph('Unlimited', CELL),
         Paragraph('Never an issue', CELL)],
        [Paragraph('Builds', CELL), Paragraph('500 per month', CELL),
         Paragraph('Eighteen projects would need 27 pushes each per month to '
                   'reach it', CELL)],
        [Paragraph('Files per deployment', CELL), Paragraph('20,000', CELL),
         Paragraph('Largest site is about 560', CELL)],
        [Paragraph('Single file size', CELL), Paragraph('25 MiB', CELL),
         Paragraph('The only one that ever bit: the 31 MB FFmpeg engine, which '
                   'is why the media studio loads it from a CDN', CELL)],
        [Paragraph('Custom domains', CELL), Paragraph('100 per project', CELL),
         Paragraph('One each', CELL)],
    ], [38 * mm, 34 * mm, 88 * mm]))

    s.append(PageBreak())

    # ------------------------------------------------------------------
    s.append(Paragraph('When something breaks', H2))

    s.append(Paragraph('The build is red', H3))
    s.append(table([
        [Paragraph('Message', CELLB), Paragraph('Cause and fix', CELLB)],
        [Paragraph('Unsupported Node version, or a syntax error in a build '
                   'script', CELL),
         Paragraph('<font face="Courier">NODE_VERSION</font> is missing. Add it as 20, for Production '
                   'and Preview, and retry.', CELL)],
        [Paragraph('Asset too large', CELL),
         Paragraph('Something large reached the upload. Every project has an '
                   '<font face="Courier">.assetsignore</font> keeping node_modules out; if this '
                   'appears, the project is building an old commit.', CELL)],
        [Paragraph('the schedule is N days old', CELL),
         Paragraph('Deliberate. The FBA fee tables are over a year old and the '
                   'build refuses to ship them. See the fee-review document in '
                   'that project.', CELL)],
        [Paragraph('lists N URLs but M pages were built', CELL),
         Paragraph('Pages were added or removed without the sitemap agreeing. '
                   'Tell me; it is a one-line fix in the audit.', CELL)],
        [Paragraph('an AdSense ID is set but the CSP does not allow…', CELL),
         Paragraph('The publisher id and the security policy disagree. Rebuild; '
                   'if it persists, the project is on an old commit.', CELL)],
    ], [52 * mm, 108 * mm]))

    s.append(Paragraph('The build is green but the site is wrong', H3))
    s.append(table([
        [Paragraph('Symptom', CELLB), Paragraph('Cause and fix', CELLB)],
        [Paragraph('Pages name a different address in their canonical tag', CELL),
         Paragraph('<font face="Courier">SITE_URL</font> does not match where the site actually '
                   'lives. Fix the variable and redeploy. This is the error that '
                   'returns 200 everywhere and still damages you.', CELL)],
        [Paragraph('Every made-up URL shows the home page', CELL),
         Paragraph('A missing <font face="Courier">404.html</font>. All eighteen have one; if this '
                   'appears, the deploy is old.', CELL)],
        [Paragraph('A language shows untranslated keys', CELL),
         Paragraph('A dictionary is missing an entry. The audit normally catches '
                   'it, so this means a deploy skipped the audit.', CELL)],
        [Paragraph('Adverts do not appear after approval', CELL),
         Paragraph('Usually an ad blocker in your own browser. Check in a '
                   'private window first, then confirm <font face="Courier">ADSENSE_ID</font> is set '
                   'and the project redeployed after you set it.', CELL)],
    ], [52 * mm, 108 * mm]))

    s.append(Paragraph('Undoing a bad deploy', H3))
    s.append(Paragraph(
        'Every deployment is kept. Open Deployments, find the last good one, and '
        'choose Rollback — the site returns to that exact build in seconds, '
        'without touching the repository. Fix the cause afterwards in your own '
        'time rather than under pressure.', BODY))

    s.append(Spacer(1, 6))
    s.append(note(
        '<b>Preview deployments are public.</b> Every branch and every pull request '
        'gets its own address, and those addresses are reachable by anyone who '
        'has the link and, in principle, by search engines. Do not put anything '
        'on a branch you would not publish.'))

    d.build(s, onFirstPage=footer, onLaterPages=footer)
    print('wrote %s' % OUT)


if __name__ == '__main__':
    build()
