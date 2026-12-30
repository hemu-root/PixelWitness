# PixelWitness

A simple Python tool that reads a photo's hidden details (EXIF metadata) using Pillow:

- **Basic info:** file name, file size, format, dimensions, and color mode
- **Camera & file metadata:** make, model, software, orientation, date/time, and all top-level EXIF tags
- **Capture settings & dates:** `DateTimeOriginal`, lens, ISO, exposure time, aperture, focal length, flash, and all Exif sub-section tags
- **GPS location:** latitude, longitude, altitude (if present), clickable Google Maps link, and all raw GPS tags

## Setup

Install the required library:

```powershell
python -m pip install -r requirements.txt
```

## Usage

Run the script and type the name of a photo file when prompted:

```powershell
python pixel_witness.py
```

Or pass the photo filename directly:

```powershell
python pixel_witness.py sample_with_exif.jpg
```

You can test it right away with the included demo image: `sample_with_exif.jpg` (contains fake camera, date, and GPS data).

> **Note:** Apps like WhatsApp, Instagram, and screenshots often strip EXIF metadata from photos for privacy, so only original photos from a camera or phone usually include these details.
