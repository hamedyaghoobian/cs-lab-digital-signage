# 🎨 Creating Dynamic Slides with QR Codes

This guide shows you how to create engaging slides with QR codes, links, schedules, and more.

---

## 📱 Adding QR Codes

### Using Online QR Generator (Free)

```markdown
## Your Slide Title

<div class="qr-section">
<div class="qr-code">
<img src="https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=YOUR_URL_HERE" alt="QR Code">
<p>Scan to visit</p>
</div>
</div>
```

**Example:**
```markdown
<img src="https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=https://arxiv.org/abs/1706.03762" alt="Paper QR">
```

### Using Local QR Code Images

1. Generate QR codes at [qr-code-generator.com](https://www.qr-code-generator.com/)
2. Save images to `assets/images/`
3. Reference in slides:

```markdown
<div class="qr-section">
<div class="qr-code">
<img src="assets/images/paper-qr.png" alt="Paper QR">
<p>Read our paper</p>
</div>
</div>
```

---

## 📅 Creating Schedule/Office Hours

Use the schedule styling for clean time-based info:

```markdown
## Office Hours

<div class="schedule-item">
<div class="schedule-time">Tuesday & Thursday • 2:00 - 4:00 PM</div>
<div class="schedule-title">Dr. Sarah Chen</div>
<div class="schedule-location">Room 301, Gates Building</div>
</div>

<div class="schedule-item">
<div class="schedule-time">Monday • 3:00 PM</div>
<div class="schedule-title">ML Workshop</div>
<div class="schedule-location">Lab 201</div>
</div>
```

---

## 🔗 Adding Link Boxes

Create clickable-looking link displays:

```markdown
## Quick Links

<span class="link-box">Website</span>
<span class="link-box">GitHub</span>
<span class="link-box">Slack</span>

<span class="link-box">Calendar</span>
<span class="link-box">Resources</span>
```

These appear as styled boxes but can be combined with actual links:

```markdown
[<span class="link-box">Visit Our Lab</span>](https://lab.edu)
```

---

## 📄 Paper Presentations

### Style 1: With QR Code

```markdown
## Latest Publication

**Neural Networks for Climate Prediction**
*Nature Machine Intelligence* • October 2025
Chen, Rodriguez, et al.

<div class="qr-section">
<div class="qr-code">
<img src="https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=https://nature.com/article" alt="Paper">
<p>Scan to read</p>
</div>
</div>
```

### Style 2: Simple List

```markdown
## Recent Papers

**Attention Is All You Need**
Vaswani et al. (2017)
[arxiv.org/abs/1706.03762](https://arxiv.org/abs/1706.03762)

**Deep Residual Learning**
He et al. (2015)
[arxiv.org/abs/1512.03385](https://arxiv.org/abs/1512.03385)
```

---

## 🎓 Resource Lists

### With Descriptions

```markdown
## Essential Resources

**ArXiv CS.AI**
Latest AI research papers published daily
[arxiv.org/list/cs.AI/recent](https://arxiv.org/list/cs.AI/recent)

**Papers With Code**
Papers with open-source implementations
[paperswithcode.com](https://paperswithcode.com/)
```

### Simple List

```markdown
## Useful Sites

- [ArXiv CS.AI](https://arxiv.org/list/cs.AI/recent)
- [Papers With Code](https://paperswithcode.com/)
- [Distill.pub](https://distill.pub/)
```

---

## 🎯 Conference Deadlines

```markdown
## Upcoming Deadlines

**NeurIPS 2026**
December 2026 • Vancouver, Canada
Submission: May 15, 2026

**ICML 2026**
July 2026 • Vienna, Austria
Submission: January 30, 2026

**ICLR 2027**
April 2027 • Kigali, Rwanda
Submission: September 28, 2026
```

---

## 💡 Design Tips

### Color Coding
The design uses a minimal palette:
- **Primary (Indigo #6366f1):** Links, accents, QR text
- **White (#ffffff):** Main headings
- **Gray (#b0b0b0):** Body text
- **Dark Gray (#808080):** Secondary text

### Typography Hierarchy
```markdown
## Main Heading (3rem)

**Bold statement (1.75rem, white)**
Regular text (1.75rem, gray)

Smaller details (1.25rem, dark gray)
```

### Spacing
- Leave blank lines between sections
- Use `---` to separate slides
- Consistent spacing creates rhythm

---

## 🎨 Advanced Layouts

### Split Content (Coming Soon)

For side-by-side content:

```markdown
<div class="split-layout">
<div class="info-card">
<h3>Research Area 1</h3>
<p>Description here</p>
</div>
<div class="info-card">
<h3>Research Area 2</h3>
<p>Description here</p>
</div>
</div>
```

### Info Cards

```markdown
<div class="info-card">
<h3>Workshop Title</h3>
<p>Description of the workshop</p>
<p>Mondays, 3:00 PM • Lab 201</p>
</div>
```

---

## 📊 Examples

### Example 1: Lab Announcement

```markdown
## New Research Project

**Understanding Large Language Models**

Investigating reasoning capabilities and limitations

**Looking for:** 2-3 graduate students
**Start date:** January 2026
**Apply:** research@lab.edu
```

### Example 2: Workshop

```markdown
## Upcoming Workshop

<div class="schedule-item">
<div class="schedule-time">Friday, Dec 1 • 2:00 PM</div>
<div class="schedule-title">Introduction to Transformers</div>
<div class="schedule-location">Room 305 • Gates Building</div>
</div>

No prerequisites required
RSVP: workshops@lab.edu
```

### Example 3: Paper + QR

```markdown
## Recommended Reading

**The Illustrated Transformer**
Jay Alammar (2018)

A visual guide to understanding attention mechanisms

<div class="qr-section">
<div class="qr-code">
<img src="https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=https://jalammar.github.io/illustrated-transformer/" alt="Tutorial">
<p>Read the tutorial</p>
</div>
</div>
```

---

## 🔧 Troubleshooting

### QR Code Not Showing
- Check URL is properly encoded
- Ensure image size is specified (200x200)
- Verify internet connection (for online QR generator)

### Styling Not Applied
- Make sure HTML divs use exact class names
- Check for typos in class names
- Ensure `<div>` tags are properly closed

### Links Not Clickable
This is a display-only slideshow. Links are visual references for people to type or scan QR codes.

---

## 🚀 Quick Start Template

```markdown
## Your Slide Title

**Main point in bold**

Supporting text explaining the concept

Key details:
- Point one
- Point two
- Point three

---

## Resources

**Useful Link Name**
Brief description
[website.com/link](https://website.com/link)

---

## Contact

<span class="link-box">lab.edu</span>
<span class="link-box">GitHub</span>
<span class="link-box">Slack</span>

Questions? email@lab.edu
```

---

Happy slide-making! 🎉
