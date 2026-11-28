# Image & Video Verification

## 1. Digital Media Provenance & Reverse Image Search

Verifying visual content requires answering:
1. When and where was this image first published on the internet?
2. Has the image been cropped, edited, flipped, or synthetically generated?
3. What contextual metadata is preserved in the file container?

### Reverse Search Engine Comparison
- **Google Lens**: Best for commercial objects, landmarks, storefronts, and products.
- **Yandex Images**: Highest accuracy for faces, human subjects, outdoor scenes, and Eastern European/Asian contexts.
- **TinEye**: Best for chronological tracking. Sort by "Oldest" to discover the earliest indexed occurrence of an image on the web.
- **Bing Visual Search**: Strong for architectural features, patterns, and regional terrain.

---

## 2. Metadata Extraction (EXIF, IPTC, XMP)

Image formats (JPEG, TIFF, PNG, HEIC) embed binary metadata blocks containing hardware and capture parameters.
- **EXIF (Exchangeable Image File Format)**: Camera make/model, shutter speed, ISO, focal length, exact timestamp, and GPS coordinates (Latitude/Longitude/Altitude).
- **Social Media Scrubbing**: Major platforms (Twitter/X, Facebook, Instagram, WhatsApp) automatically strip EXIF metadata on upload to protect user privacy. Raw images obtained via cloud links, email attachments, direct downloads, or forensics will retain metadata.

### ExifTool Practical Commands:
```bash
# Extract all metadata in structured key-value format
exiftool -a -u -g1 image.jpg

# Extract GPS coordinates specifically in decimal format
exiftool -c "%.6f" -GPSLatitude -GPSLongitude image.jpg

# Check file modification dates vs original capture dates
exiftool -Time:All image.jpg
```

---

## 3. Visual Authenticity & Manipulation Detection

### A. Error Level Analysis (ELA)
- **Principle**: JPEG uses lossy compression. When an image is re-saved, areas that were modified or pasted from another source with a different compression ratio display distinctly higher or lower error levels.
- **Interpretation**: A high-contrast ELA glow around a specific object or text block indicates digital insertion or tampering.

### B. Lighting, Reflection & Shadows
- **Shadow Consistency**: Trace lines from shadow edges through object tips back to the light source (sun or lamp). If light rays converge at conflicting angles or impossible origins, the image is composited.
- **Corneal Reflections**: In portraits, light reflected in the subject's pupils should match the ambient environment. Mismatched reflection shapes or lighting angles indicate studio manipulation or deepfakes.

### C. Synthetic & AI-Generated Media (GANs / Diffusion Models)
Look for characteristic artifacts:
- **Pupil Irregularity**: Non-circular pupils or asymmetric iris boundaries.
- **Teeth & Fingers**: Merged teeth lines, impossible finger counts, distorted fingernails.
- **Background Incoherence**: Warped architectural lines, gibberish script on signs, nonsensical geometric patterns in carpets or fences.
- **Ear Symmetry & Eyewear**: Glasses arms disappearing into ears or mismatched frames.
