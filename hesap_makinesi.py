from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import asyncio

app = FastAPI(title="Hesap Makinesi")

class Islem(BaseModel):
    sayi1: float
    sayi2: float

#  Normal API — sonucu tek seferde döndürür

@app.get("/")
def anasayfa():
    return {"mesaj": "Hesap makinesi çalışıyor. /docs adresine git."}

@app.post("/topla")
def topla(islem: Islem):
    sonuc = islem.sayi1 + islem.sayi2
    print(f"{islem.sayi1} + {islem.sayi2} = {sonuc}")
    return {"islem": "toplama", "sonuc": sonuc}

@app.post("/cikar")
def cikar(islem: Islem):
    sonuc = islem.sayi1 - islem.sayi2
    print(f"{islem.sayi1} - {islem.sayi2} = {sonuc}")
    return {"islem": "çıkarma", "sonuc": sonuc}

@app.post("/carp")
def carp(islem: Islem):
    sonuc = islem.sayi1 * islem.sayi2
    print(f"{islem.sayi1} x {islem.sayi2} = {sonuc}")
    return {"islem": "çarpma", "sonuc": sonuc}

@app.post("/bol")
def bol(islem: Islem):
    if islem.sayi2 == 0:
        raise HTTPException(status_code=400, detail="Sıfıra bölme hatası!")
    sonuc = islem.sayi1 / islem.sayi2
    print(f"{islem.sayi1} / {islem.sayi2} = {sonuc}")
    return {"islem": "bölme", "sonuc": sonuc}

#  SSE — hesabı adım adım anlatarak döndürür-  chatcpt gibi 
@app.post("/topla-stream")
def topla_stream(islem: Islem):
    async def adimlar():
        yield f"data: Sayi1 alındı: {islem.sayi1}\n\n"   #yield: parça parca gönder ve bağlantıyı kapatma
        await asyncio.sleep(0.5)                         #await: şunu bekle(0.5 saniye) sonra devam et

        yield f"data: Sayi2 alındı: {islem.sayi2}\n\n"
        await asyncio.sleep(0.5)

        yield f"data: Toplama yapılıyor...\n\n"
        await asyncio.sleep(0.8)

        sonuc = islem.sayi1 + islem.sayi2
        yield f"data: Sonuç: {sonuc}\n\n"

    return StreamingResponse(adimlar(), media_type="text/event-stream")
@app.post("/cikar-stream")
def cikar_stream(islem: Islem):
    async def adimlar():
        yield f"data: Sayi1 alındı: {islem.sayi1}\n\n"
        await asyncio.sleep(0.5)
 
        yield f"data: Sayi2 alındı: {islem.sayi2}\n\n"
        await asyncio.sleep(0.5)
 
        yield f"data: Çıkarma yapılıyor...\n\n"
        await asyncio.sleep(0.8)
 
        sonuc = islem.sayi1 - islem.sayi2
        yield f"data: Sonuç: {sonuc}\n\n"
 
    return StreamingResponse(adimlar(), media_type="text/event-stream")#SSE olduğunu belirten tür

@app.post("/carp-stream")
def carp_stream(islem: Islem):
    async def adimlar():
        yield f"data: Sayi1 alındı: {islem.sayi1}\n\n"
        await asyncio.sleep(0.5)
 
        yield f"data: Sayi2 alındı: {islem.sayi2}\n\n"
        await asyncio.sleep(0.5)
 
        yield f"data: Çarpma yapılıyor...\n\n"
        await asyncio.sleep(0.8)
 
        sonuc = islem.sayi1 * islem.sayi2
        yield f"data: Sonuç: {sonuc}\n\n"
 
    return StreamingResponse(adimlar(), media_type="text/event-stream")

@app.post("/bol-stream")
def bol_stream(islem: Islem):
    async def adimlar():
        yield f"data: Sayi1 alındı: {islem.sayi1}\n\n"
        await asyncio.sleep(0.5)

        yield f"data: Sayi2 alındı: {islem.sayi2}\n\n"
        await asyncio.sleep(0.5)

        if islem.sayi2 == 0:
            yield "data: HATA — sıfıra bölme yapılamaz!\n\n"
            return

        yield f"data: Bölme yapılıyor...\n\n"
        await asyncio.sleep(0.8)

        sonuc = islem.sayi1 / islem.sayi2
        yield f"data: Sonuç: {sonuc}\n\n"

    return StreamingResponse(adimlar(), media_type="text/event-stream")