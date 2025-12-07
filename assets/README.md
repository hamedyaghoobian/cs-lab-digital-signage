# Assets Folder

This folder contains images and other media files for your slideshow.

## 📁 Folder Structure

```
assets/
├── images/          (Your images go here)
│   ├── logo.png
│   ├── paper-cover.jpg
│   └── team-photo.jpg
└── README.md       (This file)
```

## 🖼️ Adding Images

1. Copy your image files into the `images/` folder
2. Reference them in `slides.md` using:

```markdown
![Alt text](assets/images/your-image.jpg)
```

## 📝 Supported Formats

- **JPG/JPEG** - Photos, complex images
- **PNG** - Graphics with transparency
- **GIF** - Simple animations
- **SVG** - Vector graphics (logos, icons)

## 💡 Tips

### Image Size Recommendations
- Maximum width: 1920px
- Maximum height: 1080px
- Keep file size under 2MB each

### Optimization
Before adding images, optimize them:
- Use online tools like TinyPNG or Squoosh
- Reduce resolution if too large
- Convert to appropriate format (JPG for photos, PNG for graphics)

### Naming Convention
Use descriptive, lowercase names without spaces:
- ✅ `lab-logo.png`
- ✅ `research-poster-2025.jpg`
- ✅ `team-photo-summer.jpg`
- ❌ `IMG_1234.jpg`
- ❌ `Picture 1.png`

## 🎨 Example Usage in Slides

### Simple Image
```markdown
## Our Team

![Team Photo](assets/images/team-photo.jpg)
```

### Image with Caption
```markdown
## Recent Publication

![Paper Cover](assets/images/paper-cover.jpg)

*Published in Nature, November 2025*
```

### Multiple Images
```markdown
## Lab Facilities

![Lab Space](assets/images/lab-space.jpg)

![Equipment](assets/images/equipment.jpg)
```

### Custom Size
```markdown
<img src="assets/images/logo.png" alt="Lab Logo" width="400">
```

## 📂 Organization Tips

For large collections, create subfolders:

```
assets/images/
├── logos/
├── team/
├── publications/
├── events/
└── facilities/
```

Reference them like:
```markdown
![Logo](assets/images/logos/university-logo.png)
```

## 🚀 Quick Start

1. Copy your images to `assets/images/`
2. Edit `slides.md`
3. Add image markdown: `![Description](assets/images/filename.jpg)`
4. Test in browser or on TV
5. Done!

---

**Need help?** See the main `SETUP-GUIDE.md` for more information.
