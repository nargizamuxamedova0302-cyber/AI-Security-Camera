import cv2
import requests
import time

# 1. SOZLAMALAR
TOKEN = "8117294727:AAGTv2CMjEE8ktu5CWAWereOFdw0T3aGXJ8"
CHAT_ID = "81486334"

def xabar_yubor(matn):
    # Linkni bo'laklab yig'amiz (shunda xato bo'lmaydi)
    host = "api.telegram.org"
    path = f"/bot{TOKEN}/sendMessage"
    url = f"https://{host}{path}"
    
    payload = {
        "chat_id": CHAT_ID,
        "text": matn
    }
    
    try:
        r = requests.get(url, params=payload, timeout=10)
        if r.status_code == 200:
            print(">>> TELEGRAMGA XABAR KETDI!")
        else:
            print(f">>> XATO: {r.text}")
    except Exception as e:
        print(f">>> ALOQA XATOSI: {e}")

# 2. KAMERA
cap = cv2.VideoCapture(1)
fgbg = cv2.createBackgroundSubtractorMOG2()
oxirgi_vaqt = 0

print("Dastur ishladi. Kamera oldida qimirlang...")

while True:
    ret, frame = cap.read()
    if not ret: break

    mask = fgbg.apply(frame)
    if cv2.countNonZero(mask) > 5000:
        cv2.putText(frame, "BOSQINCHI!", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 3)
        if time.time() - oxirgi_vaqt > 10:
            xabar_yubor("⚠️ Bosqinchi aniqlandi!")
            oxirgi_vaqt = time.time()
            
    cv2.imshow("Monitor", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()
