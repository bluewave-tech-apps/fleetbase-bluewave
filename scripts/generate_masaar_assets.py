import os
import math
from PIL import Image, ImageFilter

def create_transparent_mask(img_crop, is_symbol_only=True):
    """
    Creates an anti-aliased transparency mask for the 3D logo.
    Detects the neutral off-white/grey background vs the saturated and dark logo elements.
    """
    w, h = img_crop.size
    rgba = img_crop.convert('RGBA')
    pixels = rgba.load()
    
    # We create a grayscale mask image: 255 = fully opaque, 0 = fully transparent
    mask = Image.new('L', (w, h), 0)
    mask_pixels = mask.load()
    
    for y in range(h):
        for x in range(w):
            r, g, b, a = pixels[x, y]
            max_c = max(r, g, b)
            min_c = min(r, g, b)
            saturation = max_c - min_c
            luminance = 0.299 * r + 0.587 * g + 0.114 * b
            
            # White road stripes check: road is blue, stripes are white (>230)
            # surrounded by blue. 
            # Background is neutral (saturation < 18, luminance > 200)
            is_neutral_bg = (saturation < 18 and luminance > 195)
            
            # Text check (dark navy text: luminance < 140)
            is_dark_text = (luminance < 140)
            
            # Saturated elements (green, blue):
            is_saturated = (saturation >= 20)
            
            if is_saturated:
                # Strong foreground
                alpha = 255
            elif is_dark_text:
                # Text or shadow: smooth alpha based on darkness
                # Luminance 140 -> alpha 100, Luminance 40 -> alpha 255
                alpha = int(max(0, min(255, (180 - luminance) * 2.0)))
            elif is_neutral_bg:
                # Background
                # If slight drop shadow, give very soft shadow or make transparent
                if luminance < 210 and saturation > 8:
                    alpha = int(max(0, min(120, (215 - luminance) * 3)))
                else:
                    alpha = 0
            else:
                # Transition zone
                alpha = int(max(0, min(255, saturation * 10)))
                
            mask_pixels[x, y] = alpha

    # Smooth the mask slightly for clean edges
    mask = mask.filter(ImageFilter.GaussianBlur(radius=0.7))
    
    # Re-apply white road stripes if they got blurred
    # Road stripes are inside the road (x between 1000 and 1900, y between 250 and 700)
    if is_symbol_only:
        for y in range(h):
            for x in range(w):
                r, g, b, _ = pixels[x, y]
                # If white stripe: high luminance and surrounded by high mask values
                if r > 235 and g > 235 and b > 235:
                    # check nearby mask
                    if x > 5 and x < w - 5 and y > 5 and y < h - 5:
                        surrounding = (mask_pixels[x-5, y] + mask_pixels[x+5, y] + 
                                       mask_pixels[x, y-5] + mask_pixels[x, y+5]) / 4
                        if surrounding > 180:
                            mask_pixels[x, y] = 255
                            
    rgba.putalpha(mask)
    return rgba

def fit_in_square(img_rgba, size, padding_ratio=0.10):
    """
    Fits an RGBA image into a square canvas of given size with padding.
    """
    # Crop to non-transparent bbox
    bbox = img_rgba.getbbox()
    if bbox:
        cropped = img_rgba.crop(bbox)
    else:
        cropped = img_rgba
        
    cw, ch = cropped.size
    target_inner_w = int(size * (1.0 - 2 * padding_ratio))
    target_inner_h = int(size * (1.0 - 2 * padding_ratio))
    
    ratio = min(target_inner_w / cw, target_inner_h / ch)
    new_w = max(1, int(cw * ratio))
    new_h = max(1, int(ch * ratio))
    
    resized = cropped.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    square = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    offset_x = (size - new_w) // 2
    offset_y = (size - new_h) // 2
    square.paste(resized, (offset_x, offset_y), resized)
    return square

def generate_svg_wrapper(png_path, svg_path, width, height):
    """
    Creates an SVG file that embeds the high-res PNG as base64 for crisp scalable rendering.
    """
    import base64
    with open(png_path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("utf-8")
    
    svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
  <image href="data:image/png;base64,{encoded}" width="{width}" height="{height}" />
</svg>'''
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    logo_src = os.path.join(base_dir, "masar-logo-2.jpg")
    if not os.path.exists(logo_src):
        logo_src = os.path.join(base_dir, "_backup", "masar-logo-2.jpg")
        
    print(f"Loading source logo from: {logo_src}")
    master_img = Image.open(logo_src).convert('RGB')
    
    # 1. Crop symbol only (infinity road + box)
    # Symbol bbox is roughly x=[780, 1920], y=[210, 765]
    symbol_crop = master_img.crop((770, 200, 1930, 770))
    print("Processing transparent symbol...")
    symbol_rgba = create_transparent_mask(symbol_crop, is_symbol_only=True)
    
    # 2. Crop full logo (symbol + text + tagline)
    full_crop = master_img.crop((770, 200, 1930, 1345))
    print("Processing transparent full badge...")
    full_rgba = create_transparent_mask(full_crop, is_symbol_only=False)
    
    # Target directories
    targets = [
        os.path.join(base_dir, "console", "public"),
        os.path.join(base_dir, "customer-portal", "public"),
    ]
    
    # Temp output dir for master assets
    assets_dir = os.path.join(base_dir, "builds", "assets", "masaar")
    os.makedirs(assets_dir, exist_ok=True)
    
    master_symbol_png = os.path.join(assets_dir, "symbol-512.png")
    master_full_png = os.path.join(assets_dir, "masaar-logo-full.png")
    
    sym_512 = fit_in_square(symbol_rgba, 512, padding_ratio=0.08)
    sym_512.save(master_symbol_png, "PNG")
    
    # Save full badge (1024x512 or proportional)
    fb_bbox = full_rgba.getbbox()
    full_clean = full_rgba.crop(fb_bbox) if fb_bbox else full_rgba
    full_clean.save(master_full_png, "PNG")
    
    print(f"Saved master symbol: {master_symbol_png}")
    print(f"Saved master full badge: {master_full_png}")
    
    # Now generate all required icon sizes for both web apps
    sizes = {
        "favicon-16x16.png": 16,
        "favicon-32x32.png": 32,
        "mstile-150x150.png": 150,
        "apple-touch-icon.png": 180,
        "apple-touch-icon-57x57.png": 57,
        "apple-touch-icon-60x60.png": 60,
        "apple-touch-icon-72x72.png": 72,
        "apple-touch-icon-76x76.png": 76,
        "apple-touch-icon-114x114.png": 114,
        "apple-touch-icon-120x120.png": 120,
        "apple-touch-icon-144x144.png": 144,
        "apple-touch-icon-152x152.png": 152,
        "apple-touch-icon-180x180.png": 180,
        "android-chrome-192x192.png": 192,
        "android-chrome-256x256.png": 256,
        "android-chrome-512x512.png": 512,
    }
    
    # Generate multi-res favicon.ico images (16, 32, 48, 64)
    ico_images = [fit_in_square(symbol_rgba, s, padding_ratio=0.08) for s in [16, 32, 48, 64]]
    
    for pub_dir in targets:
        fav_dir = os.path.join(pub_dir, "favicon")
        img_dir = os.path.join(pub_dir, "images")
        os.makedirs(fav_dir, exist_ok=True)
        os.makedirs(img_dir, exist_ok=True)
        
        # Save sizes
        for filename, sz in sizes.items():
            dest = os.path.join(fav_dir, filename)
            sq = fit_in_square(symbol_rgba, sz, padding_ratio=0.08)
            sq.save(dest, "PNG")
            
        # Save favicon.ico to both favicon/ and root public/
        root_ico = os.path.join(pub_dir, "favicon.ico")
        fav_ico = os.path.join(fav_dir, "favicon.ico")
        ico_images[0].save(root_ico, format='ICO', sizes=[(16, 16), (32, 32), (48, 48), (64, 64)], append_images=ico_images[1:])
        ico_images[0].save(fav_ico, format='ICO', sizes=[(16, 16), (32, 32), (48, 48), (64, 64)], append_images=ico_images[1:])
        
        # Save images/icon.png and images/icon.svg
        icon_png = os.path.join(img_dir, "icon.png")
        icon_svg = os.path.join(img_dir, "icon.svg")
        sym_512.save(icon_png, "PNG")
        generate_svg_wrapper(master_symbol_png, icon_svg, 512, 512)
        
        # Save images/fleetbase-logo-svg.svg and masaar-logo.png
        flb_logo_svg = os.path.join(img_dir, "fleetbase-logo-svg.svg")
        masaar_logo_png = os.path.join(img_dir, "masaar-logo.png")
        masaar_logo_svg = os.path.join(img_dir, "masaar-logo.svg")
        full_clean.save(masaar_logo_png, "PNG")
        fw, fh = full_clean.size
        generate_svg_wrapper(master_full_png, flb_logo_svg, fw, fh)
        generate_svg_wrapper(master_full_png, masaar_logo_svg, fw, fh)
        
        print(f"Updated all branding assets in: {pub_dir}")
        
    # Also update api/public/favicon.ico
    api_ico = os.path.join(base_dir, "api", "public", "favicon.ico")
    if os.path.exists(os.path.dirname(api_ico)):
        ico_images[0].save(api_ico, format='ICO', sizes=[(16, 16), (32, 32), (48, 48), (64, 64)], append_images=ico_images[1:])
        print(f"Updated api favicon: {api_ico}")
        
    print("All branding assets generated successfully!")

if __name__ == "__main__":
    main()
