# Geospatial Intelligence (GEOINT) Fundamentals

## 1. What is Open-Source GEOINT?
Geospatial Intelligence in OSINT involves identifying the precise physical geographic location where an image, video, event, or infrastructure exists using open satellite imagery, street-level views, and environmental clues.

---

## 2. Environmental & Architectural Indicators

When analyzing an unknown location, systematically categorize visual indicators:

| Category | High-Value Clues |
| :--- | :--- |
| **Road & Transit** | Driving side (left vs right), road line colors (yellow vs white), guardrail designs, license plate formats/colors, public transit signs |
| **Infrastructure** | Electrical utility poles (concrete vs wooden, transformer shapes), street light styles, fire hydrant designs, manhole cover patterns |
| **Vegetation & Soil** | Native flora (palm trees, pine species, deciduous vs evergreen), soil color (red clay, arid sand, black earth), agricultural row patterns |
| **Architecture** | Roof angles (steep pitch for snow vs flat for arid climates), window styles, brickwork/mortar types, religious buildings |
| **Language & Signage** | Script type (Cyrillic, Arabic, Hangul, Latin), telephone number area codes, domain extensions on billboard advertisements (`.de`, `.jp`) |

---

## 3. Chronolocation & Sun Shadow Analysis

**Chronolocation** is determining the exact time of day an image was captured based on the sun's position.

### The Physics of Shadows:
- **Shadow Direction**: Points directly opposite the sun's azimuth angle.
- **Shadow Length**: Determined by the sun's elevation angle above the horizon:
  $$\tan(\theta) = \frac{\text{Object Height}}{\text{Shadow Length}}$$

### Tools & Calculation Workflow:
1. **SunCalc (`suncalc.org`)**:
   - Set candidate location and calendar date.
   - Adjust time slider until the sun's azimuth (compass direction) aligns with the shadows observed in satellite and street imagery.
2. **ShadowCalculator (`shadowcalculator.eu`)**:
   - Simulates 3D shadows of buildings and structures at any coordinate at any given hour.

---

## 4. Satellite Imagery Sources & Platforms

- **Google Earth Pro (Desktop)**: Indispensable for historical imagery sliders, 3D building models, elevation profiles, and measurement tools.
- **Sentinel Hub EO Browser (`apps.sentinel-hub.com/eo-browser`)**: European Space Agency (ESA) Sentinel-2 satellite data updated every 2-5 days (10m resolution). Useful for tracking large environmental events, construction changes, and fire/flood boundaries.
- **OpenStreetMap (OSM) & Overpass Turbo**: Query structured geographic features:
  - *Example query*: Find all roundabouts with a fountain and a church within a 5 km radius.
- **Mapillary & KartaView**: Crowdsourced, open street-level imagery covering regions where Google Street View does not operate.
