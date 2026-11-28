# Workflow: Image Verification & Geolocation

A standard operating procedure for verifying the authenticity, provenance, and geographic location of visual media.

---

## Phase 1: Artifact Preservation & Integrity
1. **Hash Master File**:
   ```bash
   sha256sum suspicious_image.jpg | tee -a evidence_log.txt
   ```
2. **Make Working Copy**:
   ```bash
   chmod 444 suspicious_image.jpg
   cp suspicious_image.jpg analysis_copy.jpg
   ```

---

## Phase 2: Metadata Extraction & Timestamp Audit
1. **Run ExifTool**:
   ```bash
   exiftool -a -u -g1 analysis_copy.jpg
   ```
2. **Evaluate Specific Tags**:
   - `Create Date` vs `Modify Date` vs `File Access Date`.
   - `Camera Model Name` & `Software` (e.g., Photoshop, GIMP, Lightroom indicate post-processing).
   - `GPS Latitude` / `GPS Longitude`: If present, verify coordinate veracity on OpenStreetMap or Google Earth.

---

## Phase 3: Provenance & Reverse Image Search
1. **Multi-Engine Reverse Search**:
   - **Google Lens**: Extract specific text or landmarks within cropped sub-regions.
   - **Yandex Images**: Test faces, full composition, and architectural patterns.
   - **TinEye**: Sort by "Oldest" to discover the earliest recorded appearance on the internet.
2. **Evaluate Chronology**:
   - Was the image published years before the purported event? (Common indicator of recycled crisis misinformation).

---

## Phase 4: Manipulation Analysis
1. **Error Level Analysis (ELA)**:
   - Run image through FotoForensics or local ELA scripts.
   - Look for mismatched compression rates around subjects, text, or background elements.
2. **Visual Inspection**:
   - Check lighting consistency: Do shadow directions of all objects point away from the same light source?
   - Look for generative AI artifacts: Incoherent background text, unnatural finger geometry, asymmetric pupil shapes.

---

## Phase 5: Geolocation & Chronolocation Triangulation
1. **Environmental Clues Cataloging**:
   - List road signs, road line colors, vehicle models/plates, flora types, building styles, and topography.
2. **Chronolocation (SunCalc)**:
   - Identify a vertical structure with a crisp cast shadow.
   - Calculate shadow angle and compare with sun azimuth on candidate dates.
3. **Satellite Confirmation**:
   - Align rooftop geometries, trees, and road layouts with high-resolution satellite imagery in Google Earth Pro.
