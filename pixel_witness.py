from PIL import Image, ExifTags

image_path = input("Enter the photo filename: ").strip()

try:
    photo = Image.open(image_path)
except FileNotFoundError:
    print(f"Sorry, I couldn't find '{image_path}'. Check the name and try again.")
    raise SystemExit()

print("File:", image_path)
print("Format:", photo.format)
print("Size:", photo.size)

exif = photo.getexif()

if not exif:
    print("No hidden EXIF details found.")
else:
    for tag_id, value in exif.items():
        tag_name = ExifTags.TAGS.get(tag_id, tag_id)
        if tag_name in ("Make", "Model", "DateTime"):
            print(f"{tag_name}: {value}")

    exif_details = exif.get_ifd(ExifTags.IFD.Exif)
    for tag_id, value in exif_details.items():
        tag_name = ExifTags.TAGS.get(tag_id, tag_id)
        if tag_name == "DateTimeOriginal":
            print(f"{tag_name}: {value}")

    gps_info = exif.get_ifd(ExifTags.IFD.GPSInfo)
    if not gps_info:
        print("GPS: Not found")
    else:
        lat_ref = gps_info.get(1)
        lat = gps_info.get(2)
        lon_ref = gps_info.get(3)
        lon = gps_info.get(4)

        if lat and lon and lat_ref and lon_ref:
            lat_decimal = float(lat[0]) + float(lat[1]) / 60 + float(lat[2]) / 3600
            if lat_ref == "S":
                lat_decimal = -lat_decimal

            lon_decimal = float(lon[0]) + float(lon[1]) / 60 + float(lon[2]) / 3600
            if lon_ref == "W":
                lon_decimal = -lon_decimal

            print(f"GPS Latitude: {lat_decimal:.6f}")
            print(f"GPS Longitude: {lon_decimal:.6f}")
            print(f"Maps Link: https://www.google.com/maps?q={lat_decimal:.6f},{lon_decimal:.6f}")
        else:
            print("GPS: Incomplete data")
