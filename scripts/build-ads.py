# -*- coding: utf-8 -*-
"""Handbook 1 — adverts, from application to the first payment."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pdfkit import *  # noqa: F401,F403
from pdfkit import (H1, SUB, H2, H3, BODY, SMALL, CELL, CELLB, MONO,
                    doc, footer, table, note, steps, today, mm, CONTENT_W,
                    Paragraph, Spacer, PageBreak)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'docs', '1-adverts-and-earning.pdf')


def build():
    d = doc(OUT, 'Adverts and earning', 'Turning the ad slots on, and what to expect')
    s = []

    s.append(Paragraph('Adverts and earning', H1))
    s.append(Paragraph(
        'How the ad slots already in the code get switched on, what Google asks '
        'for first, and what the money realistically looks like. Written for '
        'eighteen browser-tool sites on Cloudflare Pages. Updated %s.' % today(),
        SUB))

    # ------------------------------------------------------------------
    s.append(Paragraph('What is already done', H2))
    s.append(Paragraph(
        'Every one of the eighteen sites already carries the advert code. It is '
        'dormant: with no publisher id configured, the build produces no ad '
        'markup, loads no Google script and leaves the security policy strict. '
        'Nothing below requires a code change.', BODY))
    s.append(table([
        [Paragraph('Already in place', CELLB), Paragraph('Where', CELLB)],
        [Paragraph('Two ad slots per landing page, with their height reserved '
                   'so the page does not jump when an advert loads', CELL),
         Paragraph('all 18 sites', CELL)],
        [Paragraph('Tool pages deliberately kept clean — an advert beside a '
                   'running job costs the visit that would bring someone back', CELL),
         Paragraph('all 18 sites', CELL)],
        [Paragraph('Legal pages kept clean, because that is the page a reviewer '
                   'opens first', CELL),
         Paragraph('all 18 sites', CELL)],
        [Paragraph('ads.txt, written automatically when a publisher id is set '
                   'and removed when it is not', CELL),
         Paragraph('all 18 sites', CELL)],
        [Paragraph('Privacy policy paragraphs that rewrite themselves to '
                   'describe advertising only when advertising is on', CELL),
         Paragraph('all 18 sites', CELL)],
        [Paragraph('A build that fails if the publisher id and the security '
                   'policy ever disagree in either direction', CELL),
         Paragraph('all 18 sites', CELL)],
    ], [112 * mm, 48 * mm]))

    # ------------------------------------------------------------------
    s.append(Paragraph('The order things have to happen in', H2))
    s.append(Paragraph(
        'The one trap is applying too early. AdSense reviews a live site at a '
        'real domain, and a rejection is remembered: reapplying after a '
        'rejection is slower and harder than applying once, properly.', BODY))
    s.append(steps([
        '<b>Buy thetoolcove.com and attach it.</b> Applying with a .pages.dev '
        'address is the most common self-inflicted rejection. See handbook 3.',
        '<b>Let the sites sit for four to eight weeks.</b> Submit the sitemaps '
        'to Search Console and let Google index them. A site with no indexing '
        'history reads as abandoned.',
        '<b>Apply at adsense.google.com</b> with the root domain. Country India, '
        'payment currency INR. You get a publisher id — <font face="Courier">ca-pub-</font> and sixteen '
        'digits — immediately, before approval.',
        '<b>Set ADSENSE_ID on each project</b> in Cloudflare and redeploy. This '
        'also places the verification snippet Google looks for, so it doubles '
        'as proving you own the site.',
        '<b>Switch on Google’s consent banner</b> inside the AdSense dashboard '
        'before any European visitor sees an advert. Mandatory, and free.',
        '<b>Wait for review.</b> Days to a few weeks. Adverts appear on their own '
        'once approved; there is nothing further to deploy.',
    ]))

    s.append(Spacer(1, 6))
    s.append(note(
        '<b>Setting the id is the whole deployment.</b> In Cloudflare, open the '
        'project, then Settings, then Variables and Secrets, and add '
        '<font face="Courier">ADSENSE_ID = ca-pub-0000000000000000</font> for Production. Then go to '
        'Deployments and retry the most recent one. A variable change does not '
        'rebuild anything by itself — that catches people every time.', 'ok'))

    # ------------------------------------------------------------------
    s.append(Paragraph('What Google requires before it will approve', H2))
    s.append(table([
        [Paragraph('Requirement', CELLB), Paragraph('State', CELLB),
         Paragraph('Note', CELLB)],
        [Paragraph('Privacy policy disclosing third-party cookies', CELL),
         Paragraph('<b>Done</b>', CELL),
         Paragraph('All 18, seven languages, linked in every footer', CELL)],
        [Paragraph('A real contact route', CELL), Paragraph('<b>Done</b>', CELL),
         Paragraph('Contact page with email and postal address', CELL)],
        [Paragraph('An About page identifying the publisher', CELL),
         Paragraph('<b>Done</b>', CELL),
         Paragraph('Names you, and describes each tool specifically', CELL)],
        [Paragraph('Substantial original content', CELL),
         Paragraph('<b>Done</b>', CELL),
         Paragraph('672 to 1,437 words on every home page, plus 5 or 6 FAQs', CELL)],
        [Paragraph('A live site at a domain you own', CELL),
         Paragraph('<b>Pending</b>', CELL),
         Paragraph('The only thing standing in the way', CELL)],
        [Paragraph('Consent platform for EEA and UK visitors', CELL),
         Paragraph('<b>One click</b>', CELL),
         Paragraph('Google’s own CMP, enabled in the dashboard', CELL)],
        [Paragraph('Child-directed content declared', CELL),
         Paragraph('<b>Check</b>', CELL),
         Paragraph('Decide for the three games; see below', CELL)],
    ], [62 * mm, 26 * mm, 72 * mm]))

    s.append(Spacer(1, 6))
    s.append(note(
        '<b>Expect the first application to be refused, and do not panic.</b> '
        'These are utility sites with a few hundred generated pages each, and '
        'Google watches that shape closely. The usual reason given is "low value '
        'content". The answer is not more pages: it is hand-written depth on the '
        'main pages of your three strongest sites, and reapplying. A refusal is '
        'not a ban.'))

    s.append(PageBreak())

    # ------------------------------------------------------------------
    s.append(Paragraph('The three games need a decision', H2))
    s.append(Paragraph(
        'Games draw short sessions from a young audience, which is the least '
        'valuable traffic AdSense sells and the most regulated. All three now '
        'carry ad slots and none of them promise "no ads" any more, so adverts '
        'are safe to switch on. Two things to know before you do.', BODY))
    s.append(table([
        [Paragraph('Site', CELLB), Paragraph('Consideration', CELLB)],
        [Paragraph('endless-runner-jump-game', MONO),
         Paragraph('Its FAQ answers a question about children. The wording now '
                   'says the site is built for a general audience and not '
                   'directed at children, which keeps it out of the '
                   'child-directed category. If you ever change that answer back, '
                   'you must tick the child-directed box in AdSense, which '
                   'disables personalised adverts and cuts the rate sharply.', CELL)],
        [Paragraph('price-guessr<br/>higher-or-lower', MONO),
         Paragraph('Both are short-session games where a visitor sees one or two '
                   'pages. Expect a low rate per thousand views. They are worth '
                   'switching on, but they are not where the money is.', CELL)],
    ], [52 * mm, 108 * mm]))

    # ------------------------------------------------------------------
    s.append(Paragraph('What the money actually looks like', H2))
    s.append(Paragraph(
        'Revenue is views multiplied by a rate per thousand views, usually '
        'written RPM. For free browser tools aimed at a global audience, that '
        'rate is modest: visitors arrive, do one task and leave, and much of the '
        'traffic comes from countries that advertisers pay little to reach.', BODY))
    s.append(table([
        [Paragraph('Monthly page views', CELLB), Paragraph('Plausible RPM', CELLB),
         Paragraph('Monthly, roughly', CELLB)],
        [Paragraph('10,000', CELL), Paragraph('$0.50 – $2', CELL),
         Paragraph('$5 – $20 (₹400 – ₹1,700)', CELL)],
        [Paragraph('50,000', CELL), Paragraph('$1 – $3', CELL),
         Paragraph('$50 – $150 (₹4,000 – ₹13,000)', CELL)],
        [Paragraph('250,000', CELL), Paragraph('$1 – $4', CELL),
         Paragraph('$250 – $1,000 (₹21,000 – ₹84,000)', CELL)],
    ], [45 * mm, 45 * mm, 70 * mm]))
    s.append(Paragraph(
        'These are ranges, not forecasts. Treat anything you read promising a '
        'specific figure as marketing. What is reliable is the shape: nothing '
        'for several months, then slow compounding as pages are indexed and '
        'start ranking.', SMALL))

    s.append(Spacer(1, 4))
    s.append(note(
        '<b>Google pays when you reach $100, not before.</b> At the early numbers '
        'above that can take the better part of a year, and the balance simply '
        'accrues. You will also need to complete tax information and verify your '
        'address by postal PIN before the first payment is released — start '
        'those the moment they appear in the dashboard rather than at the end.',
        'cost'))

    # ------------------------------------------------------------------
    s.append(Paragraph('When to move beyond AdSense', H2))
    s.append(Paragraph(
        'AdSense is the right first step and the only one that will take a site '
        'with no traffic. The alternatives pay better but have thresholds, and '
        'applying under them is wasted effort.', BODY))
    s.append(table([
        [Paragraph('Network', CELLB), Paragraph('Threshold', CELLB),
         Paragraph('Why bother', CELLB)],
        [Paragraph('Google AdSense', CELL), Paragraph('None', CELL),
         Paragraph('Start here. Approval is the hard part, not the setup.', CELL)],
        [Paragraph('Ezoic', CELL), Paragraph('~10,000 visits/month', CELL),
         Paragraph('Tests ad placements automatically; often doubles the rate. '
                   'Costs page speed, which these sites currently win on.', CELL)],
        [Paragraph('Mediavine or Raptive', CELL),
         Paragraph('50,000+ sessions/month', CELL),
         Paragraph('The highest rates available. A year-two conversation at the '
                   'earliest, and they judge content quality strictly.', CELL)],
    ], [42 * mm, 38 * mm, 80 * mm]))

    # ------------------------------------------------------------------
    s.append(Paragraph('What to watch, and how often', H2))
    s.append(table([
        [Paragraph('When', CELLB), Paragraph('Where', CELLB), Paragraph('Looking for', CELLB)],
        [Paragraph('Weekly, 5 min', CELL), Paragraph('AdSense &#8594; Policy centre', CELL),
         Paragraph('Policy violations. Unfixed, these stop adverts on a site '
                   'entirely, and Google does not chase you about it.', CELL)],
        [Paragraph('Weekly, 5 min', CELL), Paragraph('Search Console', CELL),
         Paragraph('Pages indexed and climbing. Indexing is the leading '
                   'indicator; revenue follows it by months.', CELL)],
        [Paragraph('Monthly, 20 min', CELL), Paragraph('AdSense &#8594; Reports', CELL),
         Paragraph('Which of the eighteen earn anything. Expect the answer to '
                   'be two or three of them, and put your effort there.', CELL)],
        [Paragraph('Monthly, 20 min', CELL), Paragraph('Analytics', CELL),
         Paragraph('Which pages people actually arrive on, which is rarely the '
                   'page you expected.', CELL)],
    ], [32 * mm, 44 * mm, 84 * mm]))

    s.append(Spacer(1, 6))
    s.append(note(
        '<b>Never click your own adverts, and never ask anyone to.</b> Google '
        'detects it reliably and the penalty is a permanent ban of the account, '
        'not a warning. Testing that adverts appear is fine; clicking one to see '
        'what happens is not.'))

    d.build(s, onFirstPage=footer, onLaterPages=footer)
    print('wrote %s' % OUT)


if __name__ == '__main__':
    build()
