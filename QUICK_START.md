# Ravan VisionAI - Quick Start Guide

## ගැටළු හා විසඳුම් (Problems & Solutions)

### 1. Backend Setup කරන්න (Setup Backend)

```bash
cd D:\Ravan_VisionAI\backend
setup.bat
```

මෙය කරන්නේ:
- Virtual environment එකක් සාදයි
- සියලු dependencies install කරයි (OpenCV, MediaPipe, PyAutoGUI, FastAPI)

### 2. Gesture Control Test කරන්න (Test Gesture Control)

```bash
run.bat
```

මෙය open කරන්නේ:
- Camera එක
- Hand tracking සමග video window එකක්
- Real-time gesture control

**Gestures:**
- 👆 **1 ඇඟිල්ල (Index finger)** → Mouse cursor එක move කරයි
- 🤏 **Pinch (Index + Thumb එකට)** → Click කරයි
- 🤏🤏 **Double Pinch** → Double click කරයි
- ✌️ **2 ඇඟිලි** → Scroll up/down කරයි

Video window එකෙන් quit කරන්න `q` press කරන්න.

### 3. Frontend Run කරන්න (Optional)

```bash
cd D:\Ravan_VisionAI\frontend
npm install
npm run dev
```

Browser එකෙන් http://localhost:3000 වෙත යන්න

---

## සරල උපදෙස් (Simple Instructions)

### ප්‍රථමයෙන් කරන්න (First Time):
1. Backend setup: `backend\setup.bat`
2. Frontend setup: `cd frontend && npm install`

### භාවිතා කරන්න විදිය (How to Use):
1. Camera gesture control: `backend\run.bat`
2. කැමරාව ඉස්සරහට හිටගන්න
3. අත ඔසවන්න (palm එක camera එකට)
4. Gestures භාවිතා කරලා computer එක control කරන්න!

---

## ගැටලු විසදීම (Troubleshooting)

### Camera open වෙන්නේ නැහැ
- වෙනත් application එකක් camera එක use කරනවද බලන්න
- Camera එක plugged in ද බලන්න

### Hand detect වෙන්නේ නැහැ
- හොඳ lighting එකක් තියෙනවද බලන්න
- අත camera එකට පැහැදිලිව පෙන්වන්න
- Camera එක අතට වඩා ටිකක් ඈත්තට තියන්න

### Python නැහැ
1. Python download කරන්න: https://python.org
2. Installation වෙලාවේ "Add Python to PATH" tick කරන්න
3. Setup script එක ආයෙ run කරන්න

---

## Video Tutorial (කරන විදිය)

### Step 1: Backend Install
```
D:\Ravan_VisionAI\backend> setup.bat
```
Wait for installation...

### Step 2: Run Gesture Control
```
D:\Ravan_VisionAI\backend> run.bat
```

### Step 3: Use Gestures
- Video window එක open වෙයි
- අත camera එක ඉස්සරහට
- 1 ඇඟිල්ල point කරන්න → cursor move වෙයි
- Index finger එක thumb එකට touch කරන්න → click වෙයි
- 2 ඇඟිලි show කරලා move කරන්න → scroll වෙයි

---

## Files අවශ්‍ය නැහැ කරන්න (Don't Touch These)

✅ **භාවිතා කරන්න (Use These)**:
- `setup.bat` - ප්‍රථම වතාවට
- `run.bat` - Gesture control එක run කරන්න
- `run_api.bat` - API server එක run කරන්න

❌ **Edit කරන්න එපා (Don't Edit)**:
- `src/` folder
- `requirements.txt`
- Python files (unless you know what you're doing)

---

## අවසන් (Summary)

```
1. cd backend
2. setup.bat          (ප්‍රථම වතාවට පමණයි)
3. run.bat            (Gesture control එක run කරන්න)
4. අත camera එක ඉස්සරහට show කරන්න
5. Gestures භාවිතා කරන්න!
```

**ඉතින් සාර්ථකයි!** (That's it - Success!)

---

## Contact

Questions? Check:
- `README.md` - Main documentation
- `backend/README.md` - Backend details
- `IMPLEMENTATION_SUMMARY.md` - Complete overview
