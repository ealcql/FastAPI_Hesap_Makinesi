# Hesap Makinesi API

FastAPI ile yazılmış basit bir REST API. Toplama, çıkarma, çarpma ve bölme işlemlerini hem normal hem de SSE (adım adım) formatında sunar.

## Özellikler

- 4 temel işlem: toplama, çıkarma, çarpma, bölme
- Her işlemin SSE versiyonu — sonuç adım adım gelir
- Sıfıra bölme hatası yönetimi
- Otomatik API dokümantasyonu (`/docs`)

## Kurulum

```bash
uv pip install fastapi uvicorn
```

## Çalıştırma

```bash
uvicorn hesap_makinesi:app --reload
```

Tarayıcıda `http://localhost:8000/docs` adresini aç.

## Kullanım

### Normal istek

`POST /topla`

```json
{
    "sayi1": 10,
    "sayi2": 5
}
```

Cevap:

```json
{
    "islem": "toplama",
    "sonuc": 15.0
}
```

### SSE isteği

`POST /topla-stream` — aynı body, cevap adım adım gelir:

```
data: Sayi1 alındı: 10.0
data: Sayi2 alındı: 5.0
data: Toplama yapılıyor...
data: Sonuç: 15.0
```

## Endpoint'ler

| Endpoint | Metod | Açıklama |
|---|---|---|
| `/topla` | POST | Toplama |
| `/cikar` | POST | Çıkarma |
| `/carp` | POST | Çarpma |
| `/bol` | POST | Bölme |
| `/topla-stream` | POST | Toplama (SSE) |
| `/cikar-stream` | POST | Çıkarma (SSE) |
| `/carp-stream` | POST | Çarpma (SSE) |
| `/bol-stream` | POST | Bölme (SSE) |

