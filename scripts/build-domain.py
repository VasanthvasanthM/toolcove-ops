# -*- coding: utf-8 -*-
"""Handbook 3 — the domain, the subdomains, the certificates and the renewal."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pdfkit import (H1, SUB, H2, H3, BODY, SMALL, CELL, CELLB, MONO,
                    doc, footer, table, note, steps, today, mm, SITES,
                    Paragraph, Spacer, PageBreak)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'docs', '3-domain-ssl-and-renewal.pdf')


def build():
    d = doc(OUT, 'Domain, SSL and renewal',
            'Buying thetoolcove.com and attaching eighteen subdomains')
    s = []

    s.append(Paragraph('Domain, SSL and renewal', H1))
    s.append(Paragraph(
        'Buying the domain, pointing it at Cloudflare, giving each of the '
        'eighteen sites its own subdomain, and what happens to the certificates '
        'afterwards. One payment a year; everything else is free. Updated %s.'
        % today(), SUB))

    # ------------------------------------------------------------------
    s.append(Paragraph('What you pay for, and what you do not', H2))
    s.append(table([
        [Paragraph('Item', CELLB), Paragraph('Provider', CELLB), Paragraph('Cost', CELLB)],
        [Paragraph('.com domain', CELL), Paragraph('Cloudflare Registrar', CELL),
         Paragraph('~$10.44/yr (about ₹900)', CELL)],
        [Paragraph('Hosting, all 18 sites', CELL), Paragraph('Cloudflare Pages', CELL),
         Paragraph('₹0', CELL)],
        [Paragraph('SSL certificates, all subdomains', CELL), Paragraph('Cloudflare', CELL),
         Paragraph('₹0, renewed automatically', CELL)],
        [Paragraph('CDN and DDoS protection', CELL), Paragraph('Cloudflare', CELL),
         Paragraph('₹0', CELL)],
        [Paragraph('DNS', CELL), Paragraph('Cloudflare', CELL), Paragraph('₹0', CELL)],
        [Paragraph('Email forwarding to your Gmail', CELL), Paragraph('Cloudflare', CELL),
         Paragraph('₹0', CELL)],
        [Paragraph('<b>Total running cost</b>', CELL), Paragraph('', CELL),
         Paragraph('<b>about ₹900 a year</b>', CELL)],
    ], [62 * mm, 48 * mm, 50 * mm]))

    # ------------------------------------------------------------------
    s.append(Paragraph('Buying it', H2))
    s.append(Paragraph(
        'Cloudflare sells at wholesale cost with no markup and no renewal price '
        'rise, and includes WHOIS privacy free. If the payment works, buy there. '
        'If it does not, the fallback below costs more but changes nothing else.',
        BODY))

    s.append(Paragraph('At Cloudflare, if you have an international card', H3))
    s.append(steps([
        'dash.cloudflare.com &#8594; <b>Domain Registration</b> &#8594; <b>Register Domains</b>.',
        'Search <font face="Courier">thetoolcove</font>, choose the .com, and pay.',
        'Give real contact details — ICANN requires them. Cloudflare redacts '
        'them publicly at no charge.',
        'Leave <b>auto-renew on</b>. A lapsed domain is taken within minutes, and '
        'buying it back costs far more than the renewal.',
        '<b>Click the verification link ICANN emails you.</b> Ignore it for fifteen '
        'days and the domain is suspended and every site goes dark. Check spam.',
    ]))

    s.append(Spacer(1, 5))
    s.append(note(
        '<b>A RuPay card will not work, and neither will GPay.</b> Cloudflare '
        'charges in USD through international card rails; UPI is domestic only. '
        'Either enable international payments on a Visa or Mastercard debit card '
        'in your bank app, or use the fallback below.', 'cost'))

    s.append(Paragraph('Anywhere else, if UPI is all you have', H3))
    s.append(steps([
        'Buy <font face="Courier">thetoolcove.com</font> at Hostinger, BigRock or GoDaddy India, which '
        'take UPI and RuPay. Check the <i>renewal</i> price, not the first-year '
        'offer: ₹99 in year one often becomes ₹1,500 in year two.',
        'Untick every add-on. You do not need their privacy service, hosting, '
        'email or SSL — Cloudflare provides all of it free.',
        'At Cloudflare: <b>Add a site</b>, enter the domain, choose the <b>Free</b> plan. '
        'You are given two nameservers like <font face="Courier">xyz.ns.cloudflare.com</font>.',
        'At the registrar, find Nameservers or DNS Management, switch to '
        '<b>Custom</b>, and paste Cloudflare’s two. Save.',
        'Wait. Usually minutes, sometimes a few hours. Cloudflare emails you '
        'when the domain is active.',
        'Optional, after 60 days: transfer the domain into Cloudflare. The '
        'transfer costs one year at cost and <i>adds</i> a year, so it avoids the '
        'expensive renewal entirely.',
    ]))

    s.append(PageBreak())

    # ------------------------------------------------------------------
    s.append(Paragraph('Attaching a subdomain to a project', H2))
    s.append(Paragraph(
        'Repeat this eighteen times, once per project. It takes about a minute '
        'each. Because the domain is already on Cloudflare DNS, the record is '
        'created for you and the certificate is issued automatically.', BODY))
    s.append(steps([
        'Open the Pages project &#8594; <b>Custom domains</b> &#8594; <b>Set up a domain</b>.',
        'Enter the subdomain from the table below, for example '
        '<font face="Courier">qr.thetoolcove.com</font>. Cloudflare adds the DNS record itself.',
        'Wait for the status to read <b>Active</b>. The certificate is issued in the '
        'background, usually within a couple of minutes.',
        'Go to <b>Settings &#8594; Variables and Secrets</b> and change <font face="Courier">SITE_URL</font> to '
        '<font face="Courier">https://&lt;subdomain&gt;.thetoolcove.com</font> — no trailing slash.',
        '<b>Redeploy.</b> Until you do, every page still names the old .pages.dev '
        'address in its canonical tag and sitemap.',
        'Load the site and check one page’s source for the right canonical, and '
        'that <font face="Courier">/sitemap.xml</font> lists the new host.',
    ]))

    s.append(Spacer(1, 5))
    s.append(note(
        '<b>SITE_URL must match the address exactly.</b> It is written into every '
        'canonical tag, every hreflang alternate and every sitemap entry. If it '
        'disagrees with where the site actually lives, the site still loads '
        'perfectly and quietly tells Google its real home is somewhere else. '
        'This has already happened once on this estate.'))

    # ------------------------------------------------------------------
    s.append(Paragraph('The eighteen, and what to type', H2))
    rows = [[Paragraph('Pages project', CELLB), Paragraph('Custom domain', CELLB),
             Paragraph('SITE_URL', CELLB)]]
    for name, sub, _ in SITES:
        rows.append([
            Paragraph(name, MONO),
            Paragraph('%s.thetoolcove.com' % sub, MONO),
            Paragraph('https://%s.thetoolcove.com' % sub, MONO),
        ])
    s.append(table(rows, [60 * mm, 46 * mm, 54 * mm]))

    s.append(PageBreak())

    # ------------------------------------------------------------------
    s.append(Paragraph('The root domain', H2))
    s.append(Paragraph(
        'Nothing is deployed at <font face="Courier">thetoolcove.com</font> itself yet. Leaving it blank '
        'is untidy: it is the address people will type, the one AdSense is '
        'registered against, and the one a reviewer visits first. Three options, '
        'cheapest effort first.', BODY))
    s.append(table([
        [Paragraph('Option', CELLB), Paragraph('Effort', CELLB), Paragraph('Verdict', CELLB)],
        [Paragraph('Redirect the root to your strongest site', CELL),
         Paragraph('One Cloudflare rule', CELL),
         Paragraph('Fine for now, but a reviewer landing on a redirect learns '
                   'nothing about who you are', CELL)],
        [Paragraph('A one-page index linking all eighteen', CELL),
         Paragraph('An afternoon', CELL),
         Paragraph('<b>Recommended.</b> It is what makes eighteen scattered sites '
                   'read as one publisher, which is exactly the judgement '
                   'AdSense is making.', CELL)],
        [Paragraph('Leave it unreachable', CELL), Paragraph('None', CELL),
         Paragraph('Avoid. A dead root domain looks abandoned.', CELL)],
    ], [52 * mm, 36 * mm, 72 * mm]))

    s.append(Spacer(1, 4))
    s.append(note(
        '<b>Also decide about www.</b> Whichever you do not use should redirect to '
        'the one you do, or the same page exists at two addresses and they '
        'compete with each other. One Cloudflare redirect rule covers it.', 'ok'))

    # ------------------------------------------------------------------
    s.append(Paragraph('Certificates: what renews, and what you do', H2))
    s.append(table([
        [Paragraph('Question', CELLB), Paragraph('Answer', CELLB)],
        [Paragraph('Who issues the certificate?', CELL),
         Paragraph('Cloudflare, automatically, for every custom domain you '
                   'attach. You never see a certificate file.', CELL)],
        [Paragraph('What does it cost?', CELL), Paragraph('Nothing, ever.', CELL)],
        [Paragraph('How long does it last?', CELL),
         Paragraph('Months, and it is replaced automatically well before it '
                   'expires. There is no renewal step.', CELL)],
        [Paragraph('Will I get an expiry warning?', CELL),
         Paragraph('No, because there is nothing to warn about. If you ever see '
                   'a browser certificate warning on these sites, the cause is '
                   'the DNS record, not the certificate.', CELL)],
        [Paragraph('Is HTTP redirected to HTTPS?', CELL),
         Paragraph('Yes. The pages also send '
                   '<font face="Courier">upgrade-insecure-requests</font>, so nothing loads over '
                   'plain HTTP.', CELL)],
        [Paragraph('What about the domain itself?', CELL),
         Paragraph('<b>That is the one thing that genuinely expires.</b> Auto-renew '
                   'should stay on, and the card on file must stay valid.', CELL)],
    ], [48 * mm, 112 * mm]))

    s.append(Spacer(1, 5))
    s.append(note(
        '<b>The only real annual risk is a dead card.</b> If auto-renew fails '
        'because the card expired, the domain lapses and all eighteen sites go '
        'down at once. Set a reminder a month before the renewal date to check '
        'the card on file — that is a smaller job than recovering a lapsed '
        'domain, which is sometimes impossible.'))

    # ------------------------------------------------------------------
    s.append(Paragraph('Once the domain is live', H2))
    s.append(steps([
        'Switch all eighteen SITE_URLs and redeploy, using the table above.',
        'Search Console: add a <b>Domain property</b> for <font face="Courier">thetoolcove.com</font>, '
        'verified by one TXT record. A domain property covers the root and '
        'every subdomain, so you verify once instead of eighteen times.',
        'Submit each sitemap: <font face="Courier">https://&lt;subdomain&gt;.thetoolcove.com/sitemap.xml</font>.',
        'Set up email forwarding so a contact address on the domain reaches '
        'your Gmail, and update the contact page to use it.',
        'Give it four to eight weeks of indexing before applying to AdSense. '
        'See handbook 1.',
    ]))

    s.append(Spacer(1, 6))
    s.append(note(
        '<b>Nothing done so far is wasted.</b> The .pages.dev addresses were '
        'scaffolding. Moving to the real domain is one environment variable per '
        'project and a redeploy: no code changes, no rebuild of anything you '
        'have written, and no downtime.', 'ok'))

    d.build(s, onFirstPage=footer, onLaterPages=footer)
    print('wrote %s' % OUT)


if __name__ == '__main__':
    build()
