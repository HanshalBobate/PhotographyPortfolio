from flask import Flask, render_template
from PIL import Image, ExifTags
import os

app = Flask(__name__)




def get_exif_data(image_path):
    data = {"ISO": "N/A", "Exposure": "N/A", "Shutter": "N/A"}
    try:
        img = Image.open(image_path)
        exif = {
            ExifTags.TAGS.get(k, k): v
            for k, v in img._getexif().items()
        }

        if "ISOSpeedRatings" in exif:
            data["ISO"] = f"ISO {exif['ISOSpeedRatings']}"
        if "FNumber" in exif:
            data["Exposure"] = f"f/{exif['FNumber']}"
        if "ExposureTime" in exif:
            val = exif["ExposureTime"]
            if isinstance(val, tuple):
                val = f"{val[0]}/{val[1]}"
            data["Shutter"] = f"{val}s"
    except Exception:
        pass
    return data

@app.route('/')
def portfolio():
    img_folder = os.path.join(app.static_folder)
    images = [f"{i}.jpg" for i in range(1, 27)]
    photo_data = []

    for img_name in images:
        img_path = os.path.join(img_folder, img_name)
        data = get_exif_data(img_path)
        data["filename"] = img_name
        photo_data.append(data)

    return render_template('photography_portfolio.html', photos=photo_data)

@app.route('/t')
def portfolio_t():
    return render_template('photography_portfolio_t.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
