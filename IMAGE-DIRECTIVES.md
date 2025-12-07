# Image Directives Guide

This slideshow supports custom image sizing and CSS filters directly in your markdown!

## �️ Background Images

### Full Background
```markdown
![bg](background.jpg)
```

### Split Background - Left Side
```markdown
![bg left](background.jpg)

# Your Content Here

Content will appear on the right side.
```

### Split Background - Right Side
```markdown
![bg right](background.jpg)

# Your Content Here

Content will appear on the left side.
```

### Custom Split Size
```markdown
![bg left:33%](background.jpg)   <!-- Background takes 33%, content takes 67% -->
![bg right:40%](background.jpg)  <!-- Background takes 40%, content takes 60% -->
```

### Multiple Backgrounds
```markdown
![bg right](image1.jpg)
![bg](image2.jpg)

# Split with Multiple Backgrounds

Multiple backgrounds stack vertically in the split area.
```

## �📐 Size Directives

### Width
```markdown
![width:200px](image.jpg)
![width:50%](image.jpg)
![width:30cm](image.jpg)
![width:20em](image.jpg)
```

### Height
```markdown
![height:300px](image.jpg)
![height:50%](image.jpg)
![height:30cm](image.jpg)
```

### Both Width and Height
```markdown
![width:200px height:300px](image.jpg)
![width:50% height:400px](image.jpg)
```

## 🎨 Filter Directives

### Basic Filters (with default values)
```markdown
![blur](image.jpg)                    <!-- blur:5px -->
![brightness](image.jpg)               <!-- brightness:1.5 -->
![contrast](image.jpg)                 <!-- contrast:150% -->
![grayscale](image.jpg)                <!-- grayscale:1 -->
![hue-rotate](image.jpg)               <!-- hue-rotate:90deg -->
![invert](image.jpg)                   <!-- invert:100% -->
![opacity](image.jpg)                  <!-- opacity:0.5 -->
![saturate](image.jpg)                 <!-- saturate:2 -->
![sepia](image.jpg)                    <!-- sepia:1 -->
```

### Custom Filter Values
```markdown
![blur:10px](image.jpg)
![brightness:1.8](image.jpg)
![contrast:200%](image.jpg)
![drop-shadow:0,5px,10px,rgba(0,0,0,.4)](image.jpg)
![grayscale:0.5](image.jpg)
![hue-rotate:180deg](image.jpg)
![invert:75%](image.jpg)
![opacity:0.3](image.jpg)
![saturate:3.0](image.jpg)
![sepia:0.8](image.jpg)
```

## 🔥 Combining Directives

You can combine multiple directives:

```markdown
![width:400px blur:5px](image.jpg)
![width:50% height:300px grayscale](image.jpg)
![width:600px sepia:0.8 brightness:1.2](image.jpg)
![height:400px blur:3px opacity:0.8](image.jpg)
```

## 💡 Real Examples

### Small Profile Image
```markdown
![width:150px Photo of Dr. Chen](https://example.com/photo.jpg)
```

### Large Hero Image
```markdown
![width:800px Research Lab](https://example.com/lab.jpg)
```

### Artistic Effect
```markdown
![width:600px sepia:1 brightness:1.1 contrast:120%](https://example.com/vintage.jpg)
```

### Background Image (faded)
```markdown
![width:100% opacity:0.3 blur:2px](https://example.com/background.jpg)
```

### Highlighted Image
```markdown
![width:500px drop-shadow:0,10px,20px,rgba(124,58,237,0.5)](https://example.com/highlight.jpg)
```

## 📝 Complete Example Slides

### Example 1: Team Member with Background
```markdown
![bg right:40%](https://example.com/sarah-bg.jpg)

## Dr. Sarah Chen
**Lead Researcher**

- PhD in Machine Learning
- 15+ years experience
- Author of 50+ papers

Contact: sarah@lab.edu
```

### Example 2: Multiple Split Backgrounds
```markdown
![bg left](https://example.com/lab1.jpg)
![bg](https://example.com/lab2.jpg)

## Our Research Facilities

State-of-the-art equipment and collaborative spaces.

- 8x NVIDIA A100 GPUs
- High-performance computing cluster
- Modern collaboration areas
```

### Example 3: Full Background with Overlay
```markdown
![bg opacity:0.3](https://example.com/hero-bg.jpg)

# Welcome to CS Research Lab

Leading innovation in AI and Machine Learning

[Join Us →](https://lab.edu/join)
```

### Example 4: Product Showcase
```markdown
![bg right:50%](https://example.com/product.jpg)

## New Research Platform

**Features:**
- Real-time collaboration
- GPU acceleration
- Built-in visualization
- Cloud deployment

[Learn More →](https://lab.edu)
```

### Example 5: Before/After Comparison
```markdown
![bg left:50%](https://example.com/before.jpg)
![bg](https://example.com/after.jpg)

## Image Enhancement Results

Split view showing our algorithm's improvement.

**Left:** Original image  
**Right:** Enhanced with our method
```

### Example 6: Regular Images with Filters
```markdown
## Team Members

![width:200px Dr. Sarah Chen](https://example.com/sarah.jpg)

**Dr. Sarah Chen**  
Lead Researcher

![width:200px height:200px grayscale](https://example.com/mike.jpg)

**Dr. Michael Rodriguez**  
Senior Scientist

---

## Research Gallery

![width:400px sepia brightness:1.1](https://example.com/lab1.jpg)
![width:400px blur:2px opacity:0.7](https://example.com/lab2.jpg)
```

## 🎯 Tips

1. **Units**: If you don't specify a unit (px, %, cm, etc.), pixels (px) will be assumed
2. **Alt Text**: Any text in the brackets that's not a directive will still work as alt text
3. **Multiple Filters**: You can combine as many filters as you want
4. **Performance**: Too many heavy filters (especially blur and drop-shadow) may slow down animations

## ⚙️ Technical Details

### Supported Units
- `px` - Pixels
- `%` - Percentage
- `cm` - Centimeters
- `em` - Relative to font size
- `rem` - Relative to root font size

### Filter Format
Filters use CSS filter syntax. For `drop-shadow`, use commas instead of spaces:
```markdown
![drop-shadow:0,5px,10px,rgba(0,0,0,0.4)](image.jpg)
```

This gets converted to:
```css
filter: drop-shadow(0 5px 10px rgba(0,0,0,0.4));
```
