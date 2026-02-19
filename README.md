# Scraping a Modern E-commerce Website: A Case Study

## Overview

This project is a technical case study exploring the challenges of scraping a modern, JavaScript-heavy e-commerce website protected by Cloudflare.

Instead of focusing only on a “working scraper”, the goal is to document:
- the investigation process,
- the technical limitations encountered,
- and the engineering decisions made when traditional approaches failed.

The target platform for this study was :contentReference[oaicite:0]{index=0}.

---

## Project Goal

**Initial objective:**
- Extract product prices given a product URL using Python.

**Secondary objectives:**
- Understand how modern frontends load data
- Explore internal API usage via browser DevTools
- Evaluate the feasibility of pure HTTP scraping (`requests`)
- Decide on a sustainable and ethical solution

---

## Initial Approach

### 1. Static HTML Scraping
- Tools: `requests`, `BeautifulSoup`
- Result: ❌ Failed

**Reason:**
- Product prices are injected dynamically via JavaScript
- HTML responses did not contain price data

---

## API Exploration

Using browser DevTools (Network → Fetch/XHR), multiple internal API endpoints were identified:
- Search APIs returning product lists and IDs
- Product-related endpoints returning structured JSON
- Pricing-related endpoints

At this stage:
- Product IDs were successfully extracted
- API structures were reverse-engineered
- Requests were replicated in Python

---

## Failure Point: Cloudflare Protection

When calling internal APIs directly using `requests`, responses consistently returned:

- HTTP status `403`
- HTML responses instead of JSON
- Cloudflare challenge pages

This confirmed that:
- The APIs are **not publicly accessible**
- Requests require a validated browser context
- Header spoofing alone is insufficient

This is expected behavior for modern, protected platforms.

---

## Key Technical Insight

> If an API works in DevTools but fails in `requests`,  
> it is not a public API — it is a browser-authenticated internal service.

This distinction is critical when designing scraping systems.

---

## Final Solution

### Browser Automation

A browser-based approach was implemented using Playwright:
- Real browser execution
- JavaScript fully rendered
- Cloudflare challenges passed naturally

This allowed:
- Reliable access to price data
- Accurate extraction without bypassing security mechanisms

Trade-offs:
- Slower than HTTP scraping
- Higher resource usage
- More complex setup

---

## What This Project Demonstrates

- Understanding of modern frontend architectures
- Ability to reverse-engineer network traffic
- Awareness of bot protection systems
- Practical engineering decision-making
- Willingness to document limitations instead of hiding them

---

## What This Project Does NOT Attempt

- Bypassing Cloudflare protections
- Large-scale scraping
- Production-grade crawling
- Violating platform terms of service

---

## Conclusion

Modern websites require modern tooling.

This case study shows why:
- BeautifulSoup is insufficient for dynamic sites
- Internal APIs are often protected
- Browser automation is sometimes the only viable option

Knowing **when to stop forcing HTTP scraping** is an important engineering skill.

---

## Disclaimer

This project is for educational and research purposes only.
No data is stored, redistributed, or used commercially.
