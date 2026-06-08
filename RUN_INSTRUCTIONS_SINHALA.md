# 🎯 සරල උපදෙස් - Ravan VisionAI

## කෙටියෙන් කියනවා නම් (Quick Version)

```bash
cd D:\Ravan_VisionAI\backend
setup.bat          # පළමු වතාවට පමණයි
run.bat            # Run කරන්න
```

---

## සම්පූර්ණ උපදෙස් (Complete Instructions)

### 📋 අවශ්‍ය දේවල් (Requirements)
- ✅ Python 3.8 හෝ ඊට වැඩි version එකක්
- ✅ Webcam/Camera එකක්
- ✅ Internet connection (setup වෙලාවට)
- ✅ Windows 10/11

---

## 🚀 STEP BY STEP

### **STEP 1: Backend Setup** (ප්‍රථම වතාවට පමණයි)

1. **Command Prompt open කරන්න:**
   - Windows Key + R press කරන්න
   - `cmd` type කරන්න
   - Enter press කරන්න

2. **Backend folder එකට යන්න:**
   ```bash
   cd D:\Ravan_VisionAI\backend
   ```

3. **Setup script එක run කරන්න:**
   ```bash
   setup.bat
   ```

4. **බලාගෙන ඉන්න:**
   - Dependencies install වෙනකම් බලාගෙන ඉන්න
   - විනාඩි 2-5 ක් ගත වෙයි
   - "Setup complete!" කියලා පෙන්වනකම් බලාගෙන ඉන්න

---

### **STEP 2: Gesture Control Run කරන්න**

1. **Same Command Prompt එකේ:**
   ```bash
   run.bat
   ```

2. **සිදුවන දේ:**
   - Camera එක open වෙයි
   - Video window එකක් පෙන්නයි
   - Hand tracking annotations පෙන්නයි

---

### **STEP 3: ඔබගේ අත Position කරන්න**

1. **Camera ඉස්සරහට හිටගන්න:**
   - කැමරාව ඉන් 30-60 cm ඈත්තට
   - හොඳ lighting එකක්
   - පැහැදිලි background එකක්

2. **අත ඔසවන්න:**
   - Palm එක camera එකට face කරන්න
   - අත straight තියාගන්න
   - Fingers පැහැදිලිව පෙන්වන්න

---

### **STEP 4: Gestures භාවිතා කරන්න**

#### 👆 **1 Finger - Mouse Move**
- Index finger එක point කරන්න
- Finger එක move කරනවා වගේම cursor එක move වෙයි

#### 🤏 **Pinch - Click**
- Index finger එක thumb එකට touch කරන්න
- එකක් click වෙයි

#### 🤏🤏 **Double Pinch - Double Click**
- ඉක්මනින් pinch කරන්න දෙපාරක්
- Double click වෙයි

#### ✌️ **2 Fingers - Scroll**
- Index finger සහ middle finger දෙකම show කරන්න
- ඉහළට/පහළට move කරන්න
- Page එක scroll වෙයි

---

## 🛑 නවත්වන්න කොහොමද?

Video window එකෙන් `q` key එක press කරන්න

---

## ❓ ගැටලු විසඳීම (Troubleshooting)

### Camera open වෙන්නේ නැහැ
```
- වෙනත් app එකක් camera use කරනවද බලන්න
- Camera plugged in ද බලන්න
- Privacy settings check කරන්න
```

### Python නැහැ කියලා error එනවා
```
1. https://python.org වෙතින් Python download කරන්න
2. Install කරද්දී "Add Python to PATH" tick කරන්න
3. Computer එක restart කරන්න
4. setup.bat ආයෙ run කරන්න
```

### Hand detect වෙන්නේ නැහැ
```
- Lighting හොඳද බලන්න
- අත camera එකට පැහැදිලිව පෙන්නවද බලන්න
- අත camera එකට ටිකක් ළඟට/ඈත්තට කරන්න
- Palm එක camera එකට directly face කරන්න
```

### Cursor එක jitter වෙනවා
```
- අත ස්ථීරව තියාගන්න
- Camera එක stable surface එකක තියන්න
- backend/src/gesture_controller.py එකේ 
  smoothing_factor එක වැඩි කරන්න (0.5 → 0.7)
```

---

## 📝 Command Cheat Sheet

```bash
# Backend setup (first time only)
cd D:\Ravan_VisionAI\backend
setup.bat

# Run gesture control
run.bat

# Run API server (advanced)
run_api.bat

# Test dependencies
python test_dependencies.py
```

---

## 🎥 Frontend Run කරන්න (Optional)

Frontend එක අවශ්‍ය නම්:

```bash
cd D:\Ravan_VisionAI\frontend
npm install          # පළමු වතාවට
npm run dev          # Run කරන්න
```

Browser එකෙන්: http://localhost:3000

---

## ✅ Success Checklist

- [ ] Python installed ද?
- [ ] backend\setup.bat run කළාද?
- [ ] "Setup complete!" message එක පෙන්වුනාද?
- [ ] run.bat run කළාද?
- [ ] Camera open වුනාද?
- [ ] Video window එකේ අත පෙන්වනවද?
- [ ] Gestures වැඩ කරනවද?

---

## 🆘 Help

ගැටලු තියෙනවා නම්:
- `README.md` බලන්න
- `backend/README.md` බලන්න
- `IMPLEMENTATION_SUMMARY.md` බලන්න

---

**සාර්ථකයි!** ඔබගේ Gesture Control System ready! 🎉

Commands: `cd backend` → `run.bat` → Use gestures!
