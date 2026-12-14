from PIL import Image
from PIL.ExifTags import TAGS

AI_KEYWORDS = [
    "stable diffusion", "midjourney", "dall-e", "dalle", "firefly",
    "automatic1111", "comfyui", "novelai", "c2pa", "generative",
    "ai generated", "bing image creator", "flux", "stablediffusion"
]

def extract_image_metadata(path):
    result = {
        "metadata": {},
        "ai_metadata_found": False,
        "ai_metadata_signature": None
    }
    try:
        img = Image.open(path)
        meta = {
            "Format": img.format,
            "Mode": img.mode,
            "Dimensions": f"{img.width}x{img.height}"
        }

        # Check info dictionary (PNG text chunks, metadata)
        info_str = str(img.info).lower()
        for kw in AI_KEYWORDS:
            if kw in info_str:
                result["ai_metadata_found"] = True
                result["ai_metadata_signature"] = f"AI Software Tag Found: '{kw}' in metadata"
                meta["AI Signature"] = kw

        # Check EXIF tags
        exif = img.getexif()
        if exif:
            for tag_id, value in exif.items():
                tag_name = TAGS.get(tag_id, str(tag_id))
                val_str = str(value)
                meta[tag_name] = val_str
                val_lower = val_str.lower()
                for kw in AI_KEYWORDS:
                    if kw in val_lower and not result["ai_metadata_found"]:
                        result["ai_metadata_found"] = True
                        result["ai_metadata_signature"] = f"AI Tag Found in EXIF '{tag_name}': {kw}"

        result["metadata"] = meta
    except Exception as e:
        result["metadata"]["Error"] = str(e)

    return result
