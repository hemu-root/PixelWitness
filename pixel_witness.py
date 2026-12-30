import os
import sys
from PIL import Image, ExifTags, UnidentifiedImageError


def format_file_size(num_bytes):
    if num_bytes < 1024:
        return f"{num_bytes} bytes"
    if num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.1f} KB"
    return f"{num_bytes / (1024 * 1024):.2f} MB"


def format_value(value):
    if isinstance(value, bytes):
        if len(value) > 64:
            return f"<{len(value)} bytes of binary data>"
        try:
            text = value.decode("utf-8").strip("\x00 ")
            if text:
                return text
        except UnicodeDecodeError:
            pass
        return value.hex()
    if isinstance(value, (list, tuple)):
        return ", ".join(format_value(v) for v in value)
    if hasattr(value, "numerator") and hasattr(value, "denominator"):
        if value.denominator == 0:
            return "0"
        decimal = float(value)
        if decimal.is_integer():
            return str(int(decimal))
        return f"{decimal:.4f}"
    return str(value)


def dms_to_decimal(dms, ref):
    if not dms or len(dms) != 3:
        return None
    degrees = float(dms[0])
    minutes = float(dms[1])
    seconds = float(dms[2])
    decimal = degrees + minutes / 60 + seconds / 3600
    if ref in ("S", "W", b"S", b"W"):
        decimal = -decimal
    return decimal


def inspect_photo(image_path):
    try:
        photo = Image.open(image_path)
    except FileNotFoundError:
        print(f"Sorry, I couldn't find '{image_path}'. Check the name and try again.")
        return False
    except UnidentifiedImageError:
        print(f"Sorry, '{image_path}' is not a valid or supported image file.")
        return False
    except OSError as error:
        print(f"Sorry, I couldn't open '{image_path}': {error}")
        return False

    print("=== Basic Image Info ===")
    print(f"File: {image_path}")
    print(f"File Size: {format_file_size(os.path.getsize(image_path))}")
    print(f"Format: {photo.format}")
    print(f"Dimensions: {photo.size[0]} x {photo.size[1]} pixels")
    print(f"Color Mode: {photo.mode}")

    exif = photo.getexif()
    if not exif:
        print("\n=== Hidden EXIF Details ===")
        print("No hidden EXIF details found.")
        print("Note: Apps like WhatsApp, Instagram, and screenshots often strip EXIF data.")
        return True

    # 1. Top-level EXIF tags (Make, Model, DateTime, Software, Orientation, etc.)
    basic_tags = {}
    for tag_id, value in exif.items():
        if tag_id in (ExifTags.IFD.Exif, ExifTags.IFD.GPSInfo, ExifTags.IFD.Interop):
            continue
        tag_name = ExifTags.TAGS.get(tag_id, f"Tag {tag_id}")
        basic_tags[tag_name] = format_value(value)

    if basic_tags:
        print("\n=== Camera & File Metadata ===")
        for name, value in sorted(basic_tags.items()):
            print(f"{name}: {value}")

    # 2. Detailed Exif sub-section (DateTimeOriginal, Lens, ISO, Exposure, Aperture, etc.)
    exif_ifd = exif.get_ifd(ExifTags.IFD.Exif)
    if exif_ifd:
        print("\n=== Capture Settings & Dates ===")
        for tag_id, value in sorted(exif_ifd.items(), key=lambda item: str(ExifTags.TAGS.get(item[0], item[0]))):
            tag_name = ExifTags.TAGS.get(tag_id, f"Tag {tag_id}")
            print(f"{tag_name}: {format_value(value)}")

    # 3. GPS sub-section (Coordinates, Altitude, Google Maps link, plus all raw GPS tags)
    gps_info = exif.get_ifd(ExifTags.IFD.GPSInfo)
    print("\n=== GPS Location ===")
    if not gps_info:
        print("GPS: Not found")
    else:
        lat_ref = gps_info.get(1)
        lat = gps_info.get(2)
        lon_ref = gps_info.get(3)
        lon = gps_info.get(4)

        lat_decimal = dms_to_decimal(lat, lat_ref) if lat and lat_ref else None
        lon_decimal = dms_to_decimal(lon, lon_ref) if lon and lon_ref else None

        if lat_decimal is not None and lon_decimal is not None:
            print(f"Latitude: {lat_decimal:.6f}")
            print(f"Longitude: {lon_decimal:.6f}")
            print(f"Google Maps: https://www.google.com/maps?q={lat_decimal:.6f},{lon_decimal:.6f}")
        else:
            print("Coordinates: Incomplete GPS data")

        altitude = gps_info.get(6)
        altitude_ref = gps_info.get(5)
        if altitude is not None:
            alt_value = float(altitude)
            if altitude_ref in (1, b"\x01"):
                alt_value = -alt_value
            print(f"Altitude: {alt_value:.1f} m")

        print("--- Raw GPS Tags ---")
        for tag_id, value in sorted(gps_info.items()):
            tag_name = ExifTags.GPSTAGS.get(tag_id, f"GPS Tag {tag_id}")
            print(f"{tag_name}: {format_value(value)}")

    return True


def main():
    if len(sys.argv) > 1:
        image_path = sys.argv[1].strip()
    else:
        image_path = input("Enter the photo filename: ").strip()

    if not image_path:
        print("Please enter a photo filename.")
        raise SystemExit(1)

    ok = inspect_photo(image_path)
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
