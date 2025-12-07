# 📺 Lab Slideshow Setup Guide

Complete instructions for setting up and maintaining your USB-based lab slideshow system.

---

## 🎯 Quick Start

**You'll need:**
- USB flash drive (8GB or larger recommended)
- Computer to edit files
- Samsung Smart TV with USB port

**Time required:** 10-15 minutes for initial setup

---

## 📋 Table of Contents

1. [Initial USB Setup](#initial-usb-setup)
2. [TV Configuration](#tv-configuration)
3. [Editing Content](#editing-content)
4. [Troubleshooting](#troubleshooting)
5. [Advanced Customization](#advanced-customization)

---

## 🔧 Initial USB Setup

### Step 1: Format USB Drive

**On Mac:**
1. Insert USB drive
2. Open **Disk Utility** (Applications > Utilities)
3. Select your USB drive from the sidebar
4. Click **Erase**
5. Choose format: **MS-DOS (FAT)** or **ExFAT**
6. Name: "LabSlides" (or any name you prefer)
7. Click **Erase**

**On Windows:**
1. Insert USB drive
2. Open **File Explorer**
3. Right-click on USB drive
4. Select **Format**
5. Choose file system: **FAT32** (or **exFAT** if files > 4GB)
6. Click **Start**

**Why FAT32/ExFAT?** Most TVs only recognize these formats.

### Step 2: Copy Files to USB

1. Copy these files to the **root** of your USB drive:
   - `index.html`
   - `slides.md`

2. Your USB structure should look like:
   ```
   USB Drive (LabSlides)/
   ├── index.html
   ├── slides.md
   └── assets/ (optional - for images)
       └── images/
           └── logo.png
   ```

### Step 3: Test on Computer (Optional)

Before plugging into TV, test on your computer:

1. Open `index.html` in a web browser
2. You should see your slideshow start automatically
3. Use arrow keys to navigate:
   - **Right arrow / Space**: Next slide
   - **Left arrow**: Previous slide
   - **P**: Pause/Resume
   - **Home**: First slide
   - **End**: Last slide

**Note:** Some browsers may block loading `slides.md` due to CORS restrictions when opened locally. This is normal - it will work fine on the TV.

---

## 📺 TV Configuration

### Step 1: Connect USB to TV

1. Locate USB port on your Samsung Smart TV (usually on side or back)
2. Insert USB drive
3. Wait for TV to detect it (may take 5-10 seconds)

### Step 2: Open Slideshow

**Method A: Auto-detect (if supported)**
- TV may automatically prompt you to browse USB content
- Navigate to `index.html` and open it

**Method B: Manual navigation**
1. Press **Home** button on remote
2. Navigate to **Source** or **Apps**
3. Select **USB** or **My Files**
4. Browse to find `index.html`
5. Press **Enter** to open

**Method C: Web Browser App**
1. Open the TV's **Web Browser** app
2. Navigate to file by typing: `file:///` followed by the path
3. Or use browser's file navigation

### Step 3: Enable Auto-Play (Optional)

Some Samsung TVs can be set to auto-open USB content on startup:

1. Go to **Settings** > **General**
2. Look for **Autorun** or **USB Auto-Play**
3. Enable it
4. Select `index.html` as the default file

**Note:** This feature varies by TV model. Consult your TV's manual.

### Step 4: Adjust Display Settings

For best viewing:

1. **Picture Mode**: Set to "Standard" or "Movie"
2. **Screen Fit**: Set to "16:9" or "Fit to Screen"
3. **Sleep Timer**: Disable, or set to appropriate time
4. **Power Saving**: Disable for continuous display

---

## ✏️ Editing Content

### The Easy Way: Edit slides.md

The `slides.md` file contains all your content in simple markdown format.

**Update workflow:**
1. Remove USB from TV
2. Plug into computer
3. Open `slides.md` in **any text editor**:
   - Mac: TextEdit, VS Code, Sublime
   - Windows: Notepad, Notepad++, VS Code
   - Online: StackEdit, Dillinger
4. Make changes (see syntax below)
5. Save file
6. Safely eject USB
7. Plug back into TV
8. Refresh or reopen `index.html`

### Markdown Syntax Guide

**Slide separator:**
```markdown
---
```
Use three dashes to create a new slide.

**Headers:**
```markdown
# Large Title (h1 - centered slide)
## Medium Title (h2)
### Small Title (h3)
```

**Text formatting:**
```markdown
**Bold text**
*Italic text*
***Bold and italic***
```

**Lists:**
```markdown
Unordered list:
- Item 1
- Item 2
- Item 3

Numbered list:
1. First item
2. Second item
3. Third item
```

**Links:**
```markdown
[Link text](https://example.com)
```

**Images:**
```markdown
![Alt text](assets/images/photo.jpg)
```

**Emojis:**
Just paste them directly! 🎉 ✅ 📊 🔬

**Code:**
```markdown
Inline `code` or

​```
Code block
​```
```

### Example Slide

```markdown
## 📄 New Paper Published!

Check out our latest research in **Nature**:

**"AI Ethics in Practice"**

Authors: Smith, Jones, Williams

- Published: November 2025
- Impact Factor: 42.778
- Open Access: Yes

---
```

### Tips for Good Slides

✅ **DO:**
- Keep text concise (maximum 5-7 bullet points per slide)
- Use large fonts (automatically handled)
- Include emojis for visual interest
- Use high-contrast colors
- Test readability from distance

❌ **DON'T:**
- Overcrowd slides with text
- Use complex tables
- Include tiny images
- Write paragraphs (use bullet points)

---

## 🖼️ Adding Images

### Step 1: Organize Images

1. Create `assets/images/` folder on USB drive
2. Copy image files there
3. Supported formats: JPG, PNG, GIF, SVG

### Step 2: Reference in Markdown

```markdown
![Lab Logo](assets/images/logo.png)
```

**Image size tips:**
- Images auto-scale to 80% of slide width
- Recommended resolution: 1920x1080 or smaller
- Keep file sizes under 2MB each for smooth loading

### Step 3: Center Images

Images are automatically centered. For custom layouts, you can use HTML:

```markdown
<div style="text-align: center;">
  <img src="assets/images/photo.jpg" alt="Photo" width="600">
</div>
```

---

## 🎨 Customization

### Adjusting Slide Duration

Edit `index.html` and find this section (around line 186):

```javascript
const CONFIG = {
    slideDuration: 8000, // 8 seconds per slide
    markdownFile: 'slides.md',
    autoStart: true,
    loop: true
};
```

Change `slideDuration` to your preferred milliseconds:
- 5 seconds = `5000`
- 10 seconds = `10000`
- 15 seconds = `15000`

### Changing Colors

Edit `index.html` CSS section (lines 9-185) to customize:

**Background gradient:**
```css
background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
```

**Accent colors:**
```css
color: #ffd700;  /* Gold - for highlights */
color: #87ceeb;  /* Sky blue - for subtext */
```

**Replace with your brand colors:**
```css
background: linear-gradient(135deg, #YOUR_COLOR_1 0%, #YOUR_COLOR_2 100%);
```

### Font Size Adjustments

Find these lines in CSS:
```css
.slide h1 { font-size: 5rem; }      /* Main titles */
.slide h2 { font-size: 3.5rem; }    /* Section titles */
.slide p { font-size: 2rem; }       /* Body text */
.slide ul { font-size: 2rem; }      /* List text */
```

Increase/decrease `rem` values as needed.

---

## 🔍 Troubleshooting

### Problem: TV doesn't detect USB

**Solutions:**
- Try a different USB port on the TV
- Ensure USB is formatted as FAT32 or ExFAT
- Check USB drive is not corrupted (test on computer)
- Some TVs only support USB 2.0 (avoid USB 3.0 drives)

### Problem: HTML file won't open

**Solutions:**
- Ensure file is named exactly `index.html` (not `index.html.txt`)
- Try opening via TV's Web Browser app instead of Media Player
- Check if TV's browser supports HTML5 (most modern Samsung TVs do)

### Problem: Slides don't show / blank screen

**Solutions:**
- Ensure `slides.md` is in the same folder as `index.html`
- Check `slides.md` formatting (must use `---` to separate slides)
- Test on computer browser first
- Check TV has internet connection (needed for first load of markdown parser)

### Problem: Images don't display

**Solutions:**
- Verify image path is correct (case-sensitive)
- Use relative paths: `assets/images/photo.jpg` not absolute paths
- Check image file isn't corrupted
- Ensure images are in supported format (JPG, PNG, GIF)

### Problem: Slideshow doesn't auto-advance

**Solutions:**
- Check `CONFIG.autoStart` is `true` in `index.html`
- Press **P** key to resume if paused
- Reload the page
- Check for JavaScript errors (open browser console)

### Problem: Text is too small/large

**Solutions:**
- Adjust TV's zoom settings
- Edit CSS font sizes in `index.html`
- Change TV's screen fit settings

### Problem: Slideshow stops after one loop

**Solutions:**
- Ensure `CONFIG.loop` is `true` in `index.html`
- Check TV's sleep timer isn't turning off display

---

## 🚀 Advanced Tips

### Multiple Slideshows

Create multiple markdown files for different content:
- `slides-weekly.md`
- `slides-events.md`
- `slides-research.md`

Change active slideshow by editing `CONFIG.markdownFile` in `index.html`.

### Scheduling Updates

Use a computer/server to auto-update USB content:
1. Set up a shared drive
2. Schedule script to copy latest `slides.md` to USB
3. Or use Raspberry Pi for automatic updates

### Remote Editing

For advanced users:
1. Keep USB permanently in TV
2. Edit `slides.md` via network (if TV supports file sharing)
3. Refresh browser when changes detected

### Adding Videos

For video backgrounds or embedded content:

```html
<video autoplay loop muted width="100%">
  <source src="assets/videos/background.mp4" type="video/mp4">
</video>
```

**Note:** Keep videos small (under 50MB) for smooth playback from USB.

---

## 📱 Mobile Editing (Bonus)

You can edit `slides.md` from your phone:

**iOS:**
1. Use Files app to access USB (via computer connection)
2. Edit with apps like: Textastic, Working Copy, Kodex
3. Or use cloud storage (Dropbox, Google Drive) and sync

**Android:**
1. Use USB OTG adapter to connect drive directly
2. Edit with apps like: Markor, QuickEdit, Turbo Editor
3. Or use cloud storage and sync

---

## 🔒 Backup Strategy

**Recommended:**
1. Keep master copy of `slides.md` on your computer
2. Version control with Git (optional)
3. Backup USB drive contents weekly
4. Test updates on computer before deploying to TV

---

## 💡 Content Ideas

**What to display:**
- Lab announcements & news
- Research highlights
- Upcoming events & deadlines
- Team member spotlights
- Published papers
- Conference presentations
- Funding opportunities
- Visit hours & contact info
- Lab values & culture
- Recent achievements
- Welcome messages for new members

**Update frequency suggestions:**
- Weekly: Current events, deadlines
- Monthly: Research updates, publications
- Quarterly: Team changes, major announcements
- Annually: Lab achievements, statistics

---

## 📊 Example Update Workflow

**Weekly routine (5 minutes):**

1. Monday morning: Review what needs updating
2. Edit `slides.md` on your computer:
   - Remove past events
   - Add new announcements
   - Update deadlines
3. Save file
4. During coffee break: swap USB, update TV
5. Done!

---

## 🆘 Support

**Getting Help:**

- Check this guide first
- Test on computer browser to isolate TV issues
- Consult your TV's manual for USB playback features
- Search online for your specific TV model + "HTML USB playback"

**Common search terms:**
- "Samsung Smart TV play HTML from USB"
- "TV USB slideshow HTML"
- "Smart TV web browser USB files"

---

## 📝 Quick Reference Card

**Print this for your lab:**

```
═══════════════════════════════════════
    LAB SLIDESHOW QUICK REFERENCE
═══════════════════════════════════════

TO UPDATE SLIDES:
1. Remove USB from TV
2. Edit slides.md on computer
3. Save & eject USB safely
4. Plug back into TV

MARKDOWN BASICS:
- New slide: ---
- Title: ## Your Title
- Bold: **text**
- Bullet: - item

NEED HELP?
See full guide: SETUP-GUIDE.md

═══════════════════════════════════════
```

---

## 🎉 You're All Set!

Your lab slideshow system is ready to use. Enjoy easy content updates and professional displays!

**Next steps:**
1. Customize `slides.md` with your lab's content
2. Test on computer browser
3. Deploy to TV
4. Share this guide with lab members

**Questions or issues?** Refer back to the Troubleshooting section above.

Happy presenting! 🚀
