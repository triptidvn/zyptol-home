# Testing report

**Date:** 19 December 2026. **Tested on:** Windows 11, local copy. The public website has not been deployed yet, so items that need it are marked "To do".

## Summary

| Browser | Version tested | Result |
|---|---|---|
| Microsoft Edge | Flask app | 37 of 37 checks passed |
| Firefox | Exported site (`dist/`) | 37 of 37 checks passed |
| WebKit (the engine behind Safari) | Exported site (`dist/`) | 37 of 37 checks passed |

The checks are in `tests/test_site.py` and can be repeated at any time. Screen sizes tested: 360, 390, 768, 1024, 1280, 1440 and 1920 px wide. These were browser windows of those sizes, not physical phones or tablets.

## Speed and readability

| Measure | Phone (slow 4G, slowed processor) | Desktop (no limits) |
|---|---|---|
| Main content visible | 1.6 to 2.7 s | 0.13 s |
| Downloaded at first load | 113 KB | 208 KB |
| Layout movement (CLS) | 0 | 0 |

Measured in Chromium against a local server with compression. Figures on the real host will differ.

Text over the hero photograph has a contrast of at least 7.9:1 at the six desktop and tablet sizes measured. The accessibility guideline (WCAG AA) asks for 4.5:1.

## Problems found and fixed

| Problem | Fix |
|---|---|
| Countdown was hard to read on the wood (2.8:1) | Placed on a light panel |
| Headline could overlap bottles on portrait tablets | Those screens now use the stacked mobile layout |
| Floating WhatsApp button covered "Hand Wash" on tablets | Space added beside the product strip |
| Three descriptions mentioned packaging features that are not confirmed | Rewritten around purpose only |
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
- [ ] HTTPS is enabled. **To do after deployment**
- [ ] Website is publicly accessible. **To do after deployment**

### Final handover
- [ ] GitHub repository is submitted. **To do: repository is ready locally, not yet uploaded**
- [x] Complete source code is ready
- [ ] Live website URL is shared. **To do after deployment**
- [x] Technical documentation is ready
- [ ] Administrative access is handed over to Zyptol. **To do (see `final_handover.md`)**

## Still to check by hand

- Send one real WhatsApp message and confirm Zyptol receives it. The tests open the chat but do not send.
- Open the live site on a real Android phone and a real iPhone.
- Run `tests/test_site.py` with the live address after deployment.
