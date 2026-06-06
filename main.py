from fastapi import FastAPI, Query, Response
from fastapi.responses import StreamingResponse
import qrcode
from io import BytesIO

app = FastAPI(title="QR Generator API", description="Generate QR codes instantly from any text or URL")

@app.get("/generate")
async def generate_qr(
    data: str = Query(..., description="Text or URL to encode"),
    size: int = Query(300, description="Image size in pixels (width = height)")
):
    # Create QR code instance
    qr = qrcode.QRCode(box_size=10, border=4)
    qr.add_data(data)
    qr.make(fit=True)

    # Generate image and resize
    img = qr.make_image(fill_color="black", back_color="white")
    img = img.resize((size, size))

    # Save to an in‑memory byte stream
    img_bytes = BytesIO()
    img.save(img_bytes, format="PNG")
    img_bytes.seek(0)

    return StreamingResponse(img_bytes, media_type="image/png")