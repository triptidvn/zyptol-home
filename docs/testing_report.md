# Testing report

**Date:** 19 December 2026. **Tested on:** Windows 11, against the live website.

- Website: https://zyptol-home.onrender.com
- Source code: https://github.com/triptidvn/zyptol-home

## Summary

| Browser | Result on the live website |
|---|---|
| Microsoft Edge | 37 of 37 checks passed |
| Firefox | 37 of 37 checks passed |
| WebKit (the engine behind Safari) | 37 of 37 checks passed on the second run |

On the first WebKit run, one room picture had not finished loading. It loaded in five of five repeat visits, all 76 published image files open correctly, and the full second run passed. We treat it as a one-off network delay on the free hosting plan.

The checks are in `tests/test_site.py` and can be repeated at any time. Screen sizes tested: 360, 390, 768, 1024, 1280, 1440 and 1920 px wide. These were browser windows of those sizes, not physical phones or tablets.

## Speed and readability

| Measure | Phone (slow 4G, slowed processor) | Desktop (no limits) |
|---|---|---|
| Main content visible | 1.6 to 4.6 s | 0.4 s |
| Downloaded at first load | 114 KB | 209 KB |
| Layout movement (CLS) | 0 | 0 |

Measured three times on the live website in Chromium. The phone figures were 4.6, 1.7 and 1.6 s. These runs do not include waking the site: on the free plan it sleeps after 15 minutes without visitors, and the next visit can take about a minute.

Text over the hero photograph has a contrast of at least 7.9:1 at the six desktop and tablet sizes measured. The accessibility guideline (WCAG AA) asks for 4.5:1.

## Problems found and fixed

| Problem | Fix |
|---|---|
| Countdown was hard to read on the wood (2.8:1) | Placed on a light panel |
| Headline could overlap bottles on portrait tablets | Those screens now use the stacked mobile layout |
| Floating WhatsApp button covered "Hand Wash" on tablets | Space added beside the product strip |
| Three descriptions mentioned packaging features that are not confirmed | Rewritten around purpose only |
| On slow phones the page jumped down as the text arrived (movement 0.43) | Text is now sent before the picture, and countdown space is reserved (movement 0) |
| Firefox warned about an unnecessary image preload | Removed |
| Logo and font files were larger than needed | Reduced from 39 to 14 KB and 65 to 23 KB |

## Official quality-control checklist

### Website design
- [x] Zyptol Home logo is displayed correctly
- [x] Website has a consistent brand identity
- [x] Homepage is visually attractive (reviewed by eye on desktop, tablet and mobile)
- [x] About section is complete
- [x] All five products are showcased
- [x] Product descriptions are properly written
- [x] Product images are high quality (illustrative, and labelled as such)
- [x] Website looks professional and original

### Functionality
- [x] Navigation works correctly
- [x] All buttons work
- [x] WhatsApp integration works: a click opens WhatsApp in a new tab with the message filled in
- [x] The supplied number, +91 89790 60374, is used in all 17 links
- [x] Product-specific messages work
- [x] Countdown displays days, hours, minutes and seconds
- [x] Countdown uses the correct launch date and IST, and matches in India, Los Angeles and Auckland
- [x] Countdown reaches zero correctly, never goes negative and shows "We're Live!" (simulated clock)
- [x] All links work

### Responsiveness
- [x] Mobile layout is tested
- [x] Tablet layout is tested
- [x] Desktop layout is tested
- [x] Images adjust correctly
- [x] Text is readable on all devices

### Technical quality
- [x] Website loads properly
- [x] No broken images
- [x] No broken links
- [x] No major console errors
- [x] Basic SEO is implemented
- [x] HTTPS is enabled, and http addresses redirect to it
- [x] Website is publicly accessible, and was opened on a phone

### Final handover
- [x] GitHub repository is public and ready to submit
- [x] Complete source code is ready
- [x] Live website URL is ready to share
- [x] Technical documentation is ready
- [ ] Administrative access is handed over to Zyptol. **To do (see `final_handover.md`)**

## Still to do by hand

- Send one real WhatsApp message and confirm Zyptol receives it. The tests open the chat but do not send.
- Open the live site on both an Android phone and an iPhone.
- Transfer the repository and hosting to Zyptol's accounts.
