# PixelWitness

A simple Python tool that reads a photo's hidden details (EXIF metadata) using Pillow:

- Image format and size
- Camera make and model
- Date and time taken (`DateTime` and `DateTimeOriginal`)
- GPS coordinates (converted to decimals) with a Google Maps link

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

You can test it right away with the included demo image: `sample_with_exif.jpg` (contains fake camera, date, and GPS data).

> **Note:** Apps like WhatsApp and Instagram often strip EXIF metadata from photos for privacy, so only original photos from a camera or phone usually include these details.
