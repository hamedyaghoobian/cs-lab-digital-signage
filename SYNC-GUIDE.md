# Slides Sync Guide

This guide explains how to update your slideshow content and sync it to your TV.

## 📝 Updating Your Slides

### Step 1: Edit slides.md
Simply edit the `slides.md` file with your new content. Use `---` to separate slides.

Example:
```markdown
## First Slide

Your content here

---

## Second Slide

More content here
```

### Step 2: Sync to index.html
Run one of these commands to sync your changes:

**Using Python:**
```bash
python3 sync-slides.py
```

**Using Node.js:**
```bash
node sync-slides.js
```

**Or if made executable:**
```bash
./sync-slides.py
# or
./sync-slides.js
```

### Step 3: Copy to TV
Copy the updated `index.html` file to your USB drive and open it on your TV's browser.

## 🎯 Quick Workflow

1. Edit `slides.md`
2. Run `python3 sync-slides.py`
3. Copy `index.html` to USB
4. Plug into TV and open in browser

## ⚡ Keyboard Controls (on TV)

- **Space / Arrow Right**: Next slide
- **Arrow Left**: Previous slide
- **Home**: First slide
- **End**: Last slide
- **P**: Pause/Resume auto-advance
- **T**: Toggle Dawn/Dusk theme

## 🎨 Markdown Features Supported

- Headers: `#`, `##`, `###`
- Bold: `**text**`
- Italic: `*text*`
- Links: `[text](url)`
- Images: `![alt](url)`
- Lists: `- item` or `1. item`
- Code: `` `code` ``
- Blockquotes: `> quote`

## 🔧 Troubleshooting

### Changes not showing on TV?
Make sure you:
1. Ran the sync script after editing `slides.md`
2. Copied the NEW `index.html` to USB (overwrite the old one)
3. Refreshed the browser on TV (or reopened the file)

### Script not working?
Make sure you're in the LabSlides folder when running the script:
```bash
cd /Users/hamed/Projects/LabSlides
python3 sync-slides.py
```

## 📋 File Structure

```
LabSlides/
├── index.html          ← Copy this to USB for TV
├── slides.md           ← Edit this file
├── sync-slides.py      ← Python sync script
├── sync-slides.js      ← Node.js sync script
└── SYNC-GUIDE.md       ← This file
```

## ⚙️ Configuration

In `index.html`, you can adjust:
- `slideDuration: 8000` - Time per slide in milliseconds (8000 = 8 seconds)
- `autoStart: true` - Auto-play on load
- `loop: true` - Loop back to first slide after last

Find these in the `CONFIG` object around line 937.
