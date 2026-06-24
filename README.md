# MrHassanAi - Text to Video Creator

Waxaa leh app-kaan aad u sameyn kartaa videooyin qoraal ka soo baxa!

## Sida Loogu Daawo

1. **Rakib Python** (haddii aysan jirin): https://www.python.org/downloads/

2. **Rakib dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Heshiis API key Replicate**:
   - Tag https://replicate.com/signup
   - Hel API key-kaaga: https://replicate.com/account/api-tokens
   - Copy file `.env.example` ee `.env`:
     ```bash
     copy .env.example .env
     ```
   - Ku dari API key-kaaga `.env` file:
     ```
     REPLICATE_API_TOKEN=r8_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
     ```

4. **Run server**:
   ```bash
   python server.py
   ```

5. **Ku dawo browser**:
   - Tag http://localhost:5000
   - Qor prompt-kaaga (tusaale: "badda iyo cirifkii")
   - Dooro style-ka
   - Riix "Samey Video"!

## Features

- **4 Styles**: Cinematic, Animated, Realistic, Cartoon
- **AI Video Generation** (Replicate API)
- **Fallback**: Haddii API aysan shaqeynin, waxaa isticmaalaa canvas animation
- **Download video-ga**

## Waxyaabaha Loo Isticmaalo

- Flask - Backend server
- Replicate - AI video generation
- HTML/CSS/JS - Frontend
