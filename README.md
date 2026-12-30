# PixelWitness

A simple Python tool that reads a photo's hidden details (EXIF metadata) using Pillow:

- **Basic info:** file name, file size, format, dimensions, and color mode
- **Camera & file metadata:** make, model, software, orientation, date/time, and all top-level EXIF tags
- **Capture settings & dates:** `DateTimeOriginal`, lens, ISO, exposure time, aperture, focal length, flash, and all Exif sub-section tags
- **GPS location:** latitude, longitude, altitude (if present), clickable Google Maps link, and all raw GPS tags

## How to use

1. **Download the project** — click the green **Code** button on GitHub and choose **Download ZIP** (then unzip it), or run:
   ```powershell
   git clone https://github.com/hemu-root/PixelWitness.git
   cd PixelWitness
   ```
2. **Install Pillow** (one-time setup):
   ```powershell
   python -m pip install -r requirements.txt
   ```
3. **Put a photo** in the `PixelWitness` folder (or try the included `sample_with_exif.jpg` demo photo).
4. **Run the script:**
   ```powershell
   python pixel_witness.py
   ```
5. **Type the photo filename** when asked and press Enter (for example: `sample_with_exif.jpg`).

You can also pass the filename directly:

```powershell
python pixel_witness.py sample_with_exif.jpg
```

## Example output

Running `python pixel_witness.py sample_with_exif.jpg` gives:

```text
=== Basic Image Info ===
File: sample_with_exif.jpg
File Size: 234.9 KB
Format: JPEG
Dimensions: 1200 x 1600 pixels
Color Mode: RGB

=== Camera & File Metadata ===
DateTime: 2026:12:31 01:08:00
Make: PixelWitness Demo Cam
Model: PW-100

=== Capture Settings & Dates ===
DateTimeOriginal: 2026:12:31 00:45:12

=== GPS Location ===
Latitude: 28.613900
Longitude: 77.209000
Google Maps: https://www.google.com/maps?q=28.613900,77.209000
--- Raw GPS Tags ---
GPSLatitudeRef: N
GPSLatitude: 28, 36, 50.0400
GPSLongitudeRef: E
GPSLongitude: 77, 12, 32.4000
```

> **Note:** Apps like WhatsApp, Instagram, and screenshots often strip EXIF metadata from photos for privacy, so only original photos from a camera or phone usually include these details. `sample_with_exif.jpg` contains fake demo data only.
