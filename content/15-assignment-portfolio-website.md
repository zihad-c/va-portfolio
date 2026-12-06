---
title: Portfolio Website (this site)
slug: portfolio-website
cls: 15
kind: Assignment
skill: Personal branding
tools: [HTML/CSS, GitHub Pages, Cloudflare, Calendly]
brief: Launch a portfolio website in my own name with Home, Services, Portfolio and Contact sections and at least 4 projects.
made: zihadchowdhury.com (Home, Services, Background, Process, Clients, FAQ, Contact) plus this portfolio at portfolio.zihadchowdhury.com, with all course projects and Calendly booking.
---

## Two sites, one brand

| Site | Job | Sections |
|---|---|---|
| **zihadchowdhury.com** | Win the first call | Home (hero + proof strip) · Services · Background · Process · Clients · FAQ · Contact |
| **portfolio.zihadchowdhury.com** | Prove I can do the work | Work samples (one card per project) · a full page for each project · Contact |

Both use the same colours, fonts (Poppins and Inter), logo and buttons, so moving between them feels like one site.

## Requirements checklist

| Requirement | Where |
|---|---|
| **Home** | Main site hero: "Your dedicated virtual assistant", with book-a-call and résumé buttons |
| **Services** | Main site: Inbox management · Calendar & scheduling · Research & reports · Social media support |
| **Portfolio: at least 4 projects, each with a 1-line description** | This site: every course project has a card with Brief, What I made and Tools, and its own page |
| **Contact with Calendly** | Every page ends with "Book a free 20-min call" (Calendly) and an email link |
| **Live and fast** | Static HTML on GitHub Pages behind Cloudflare DNS. No page builder, no tracking scripts, images sized for the web |

## How it's built

- **Content:** each project is one Markdown file with a short header (title, class, brief, what I made, tools).
- **Build:** a small script turns those files into pages and adds a card to the homepage, so a new project takes minutes to publish.
- **Hosting:** GitHub Pages (free) with a custom subdomain; DNS on Cloudflare (CNAME `portfolio` → `zihad-c.github.io`), with HTTPS enforced.
- **Accessibility:** skip link, visible keyboard focus, real headings, alt text on every design, and colours that pass WCAG AA contrast.

## Advanced: SEO

| Page | Title tag | Meta description |
|---|---|---|
| Portfolio home | Portfolio \| Zihad Chowdhury, Virtual Assistant | Work samples from Zihad Chowdhury, virtual assistant: inbox, scheduling, research and social media projects. |
| Each project | [Project title] \| Zihad Chowdhury, VA Portfolio | The one-line brief of that project |
| Main site | Zihad Chowdhury \| Virtual Assistant for Founders & Creatives | Zihad Chowdhury is a detail-oriented virtual assistant for founders, coaches and creators… |

Every page also has a canonical URL and Open Graph tags, so links shared on LinkedIn show a proper title, description and image.

<p class="note">Next step after launch: search Google for "Zihad Chowdhury virtual assistant", screenshot where the site appears, and submit both sites in Google Search Console.</p>
