# Voice Controlled YouTube

Bolo aur YouTube control ho jaye - koi mouse/keyboard touch karne ki zarurat
nahi.

## Commands

| Bolo | Kya hota hai |
|---|---|
| "next video" | Agli video |
| "previous video" | Pichli video |
| "pause" | Video pause (agar chal rahi ho) |
| "play" | Video play (agar ruki ho) |
| "plus 10" ya "forward" | 10 second aagay |
| "minus 10" ya "backward" | 10 second peechay |
| "close" ya "exit" | Program band ho jata hai |

**Nazuk baat:** YouTube mein play/pause ek hi button (toggle) hai, is liye
"pause" aur "play" dono waqt wahi shortcut key dabti hai. Matlab agar video
already pause hai aur tum "pause" bolo, to wo ULTI play ho jayegi. Bolne se
pehlay dekh lo video kis state mein hai.

## Setup

```
pip install -r requirements_voice.txt
```

Agar `pyaudio` install nahi ho raha (Windows par kabhi kabhi error deta hai):
```
pip install pipwin
pipwin install pyaudio
```

## Chalane ka tareeqa (manual)

1. Browser mein YouTube video khol lo aur us tab par click kar ke active karo
2. Terminal mein:
   ```
   python voice_youtube_control.py
   ```
3. "Ready!" message aane ke baad koi bhi command bolo

Internet connection zaroori hai (voice recognition Google ke server se hoti
hai, offline nahi chalega).

## AUTO-START (laptop on hotay hi khud chalay)

1. `Win + R` dabao, type karo `shell:startup`, Enter dabao — ye Windows ka
   Startup folder khol dega.

2. `start_voice_youtube.bat` file ko copy kar ke isi Startup folder mein
   paste kar do.

3. `start_voice_youtube.bat` file ko **usi folder mein rakho jahan
   `voice_youtube_control.py` hai** (dono files sath honi chahiye), warna
   `.bat` file usay dhoond nahi payegi. Agar alag rakhna hai to `.bat` file
   ke andar path edit kar dena.

4. Ab jab bhi laptop on/restart hoga, ye script khud background mein chalna
   shuru ho jayega (koi window nazar nahi ayegi, `pythonw` use kiya hai).

5. Band karne ke liye bas bol do **"close"** — program khud band ho jayega.
   (Agar kabhi zaroorat pare to Task Manager > Details mein `pythonw.exe`
   dhoond kar End Task bhi kar sakte ho.)

## Agar recognition sahi kaam na kare

- Achi microphone use karo (laptop ka built-in mic background noise zyada
  pick karta hai) — headset/earphones ka mic behtar rehta hai
- Shor wale mahol mein accuracy kam ho sakti hai
- Commands clearly aur normal speed mein bolo, bohot jaldi ya bohot dheere
  bolne se galat samjha ja sakta hai
