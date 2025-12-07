# 📺 Lab Slideshow System

A complete USB-based slideshow system for displaying lab announcements, research updates, and news on any Smart TV. Simple markdown editing, professional presentation, no internet required!

## ✨ Features

- 📝 **Easy Editing** - Write slides in simple markdown
- 🖥️ **Universal Compatibility** - Works on any Smart TV with USB
- 🔄 **Auto-Loop** - Slideshow runs continuously
- 🎨 **Professional Design** - Beautiful gradient backgrounds and typography
- 📱 **Edit Anywhere** - Update slides on any computer
- 💾 **No Installation** - Just plug and play
- 🚀 **Fast Updates** - Edit, save, done!
- 🖼️ **Image Support** - Add photos, logos, graphics
- ⚡ **Zero Dependencies** - Runs completely offline

## 🚀 Quick Start

### 1. Setup (5 minutes)

1. **Format USB drive** to FAT32 or exFAT
2. **Copy files** to USB root:
   - `index.html`
   - `slides.md`
   - `assets/` folder (optional)
3. **Plug USB into TV**
4. **Open** `index.html` in TV's file browser
5. **Done!** Slideshow starts automatically

### 2. Edit Content

1. Remove USB from TV
2. Open `slides.md` in any text editor
3. Make changes
4. Save file
5. Plug USB back into TV

That's it! 🎉

## 📁 What's Included

```
LabSlides/
├── index.html          - Main slideshow viewer
├── slides.md           - Your content (edit this!)
├── editor.html         - Web-based editor (bonus)
├── SETUP-GUIDE.md      - Detailed setup instructions
├── README.md           - This file
└── assets/
    ├── images/         - Put your images here
    └── README.md       - Image usage guide
```

## 📝 Markdown Syntax

### Slide Separator
```markdown
---
```

### Headers
```markdown
# Large Title (centered)
## Section Header
### Subsection
```

### Formatting
```markdown
**Bold text**
*Italic text*
`Code or commands`
```

### Lists
```markdown
- Bullet point 1
- Bullet point 2

1. Numbered item
2. Another item
```

### Images
```markdown
![Alt text](assets/images/photo.jpg)
```

### Emojis
Just paste them! 🎉 ✅ 📊 🔬

## 🎬 Example Slide

```markdown
## 📄 New Paper Published!

Check out our latest research in **Nature**:

**"AI Ethics in Practice"**

- Published: November 2025
- Authors: Smith, Jones, Williams
- Impact Factor: 42.778

---
```

## 🎨 Customization

### Change Slide Duration

Edit `index.html` (line ~186):

```javascript
const CONFIG = {
    slideDuration: 8000, // Change this (milliseconds)
    // 5 seconds = 5000
    // 10 seconds = 10000
};
```

### Change Colors

Edit `index.html` CSS section:

```css
/* Background gradient */
background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);

/* Accent colors */
color: #ffd700;  /* Gold */
color: #87ceeb;  /* Sky blue */
```

### Change Fonts

Edit `index.html` CSS section:

```css
.slide h1 { font-size: 5rem; }      /* Main titles */
.slide h2 { font-size: 3.5rem; }    /* Section titles */
.slide p { font-size: 2rem; }       /* Body text */
```

## 🛠️ Tools Included

### 1. Main Slideshow (`index.html`)
- Displays slides on TV
- Auto-advances and loops
- Keyboard/remote control support

**Controls:**
- `→` / `Space` - Next slide
- `←` - Previous slide
- `Home` - First slide
- `End` - Last slide
- `P` - Pause/Resume

### 2. Markdown Editor (`editor.html`)
- Live preview as you type
- Auto-save to browser
- Download button
- Syntax highlighting
- Slide counter

**Open in browser:**
```
file:///path/to/LabSlides/editor.html
```

**Keyboard shortcuts:**
- `Cmd/Ctrl + S` - Download slides.md
- `Cmd/Ctrl + /` - Show help

## 📖 Documentation

- **[SETUP-GUIDE.md](SETUP-GUIDE.md)** - Complete setup and usage instructions
- **[assets/README.md](assets/README.md)** - Image management guide

## 💡 Use Cases

Perfect for:
- Academic labs & research groups
- Department announcements
- Conference displays
- Office lobbies
- Student organizations
- Event schedules
- Team updates

## 🔧 Troubleshooting

### TV doesn't detect USB
- Format as FAT32 or ExFAT
- Try different USB port
- Check USB drive isn't corrupted

### Slides don't show
- Ensure `slides.md` is in same folder as `index.html`
- Check markdown formatting (use `---` to separate slides)
- Test on computer browser first

### Images don't display
- Verify path: `assets/images/filename.jpg`
- Check image format (JPG, PNG, GIF)
- Use relative paths, not absolute

### More help?
See **[SETUP-GUIDE.md](SETUP-GUIDE.md)** for detailed troubleshooting.

## 🎯 Workflow Example

**Weekly routine:**

1. **Monday morning** (5 minutes)
   - Remove USB from TV
   - Plug into computer
   - Open `slides.md`
   - Update announcements, deadlines, events
   - Save file
   - Eject USB safely

2. **During coffee break**
   - Plug USB back into TV
   - New content displays automatically

3. **Done!** ✅

## 📊 Technical Details

- **File size:** ~30KB (excluding images)
- **Dependencies:** None (uses CDN for markdown parser)
- **Browser support:** All modern browsers
- **TV compatibility:** Samsung, LG, Sony Smart TVs
- **USB format:** FAT32 or exFAT
- **Resolution:** Responsive (adapts to any screen)

## 🌟 Advantages

### vs PowerPoint/Google Slides
- ✅ No software needed
- ✅ Edit in any text editor
- ✅ Version control friendly
- ✅ Tiny file size
- ✅ Fast updates

### vs Raspberry Pi
- ✅ Lower cost ($15 USB vs $75 Pi)
- ✅ Simpler setup (5 min vs 30 min)
- ✅ More reliable (no OS to crash)
- ✅ Edit on any computer

### vs Smart TV Apps
- ✅ No internet required
- ✅ No account/login needed
- ✅ Complete control
- ✅ Works on any TV brand

## 🤝 Tips for Success

### Content Best Practices
- Keep slides concise (5-7 bullet points max)
- Use large, readable fonts (handled automatically)
- Add emojis for visual interest
- Test readability from distance
- Update regularly to keep fresh

### Maintenance
- Backup `slides.md` on computer
- Keep master copy in cloud storage
- Test updates on computer before deploying
- Replace USB drive yearly (wear prevention)

### Organization
- Keep images under 2MB each
- Use descriptive filenames
- Create subfolders for large collections
- Delete old/unused images

## 📦 Deployment Checklist

- [ ] Format USB drive (FAT32/exFAT)
- [ ] Copy `index.html` to USB root
- [ ] Copy `slides.md` to USB root
- [ ] Copy `assets/` folder (if using images)
- [ ] Test on computer browser
- [ ] Plug USB into TV
- [ ] Navigate to `index.html`
- [ ] Verify slideshow starts
- [ ] Check slide duration (adjust if needed)
- [ ] Confirm loop works
- [ ] Test remote control navigation

## 🎓 Learning Resources

### Markdown
- [Markdown Guide](https://www.markdownguide.org/)
- [Markdown Cheatsheet](https://github.com/adam-p/markdown-here/wiki/Markdown-Cheatsheet)

### HTML/CSS (for customization)
- [MDN Web Docs](https://developer.mozilla.org/)
- [W3Schools](https://www.w3schools.com/)

## 📄 License

This project is free to use for any purpose. No attribution required.

Feel free to:
- Modify for your needs
- Share with colleagues
- Use commercially
- Customize completely

## 🆘 Support

**Having issues?**

1. Check **[SETUP-GUIDE.md](SETUP-GUIDE.md)** troubleshooting section
2. Test on computer browser to isolate TV issues
3. Verify all files are in correct locations
4. Check markdown syntax (especially `---` separators)

**Common fixes:**
- Reformat USB drive
- Update TV firmware
- Use different USB port
- Try smaller USB drive (some TVs have limits)

## 🎉 You're Ready!

Everything you need is included. Just:
1. Customize `slides.md` with your content
2. Copy to USB
3. Plug into TV
4. Enjoy your professional slideshow!

**Happy presenting!** 🚀

---

**Questions?** Refer to [SETUP-GUIDE.md](SETUP-GUIDE.md) for detailed instructions.

**Need to edit?** Use [editor.html](editor.html) for live preview.

**Adding images?** See [assets/README.md](assets/README.md) for image guide.
