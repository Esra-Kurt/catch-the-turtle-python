import turtle
import random

# 1. Sahneyi (Ekranı) kuralım
ekran = turtle.Screen()
ekran.bgcolor("purple")
ekran.title("Kaplumbağayı Yakala")

# 2. Oyuncu Kaplumbağayı (k) oluşturalım
k = turtle.Turtle()
k.shape("turtle")
k.color("white")
k.penup()
k.speed(0)

# 3. Skor Yazıcısı
skor = 0
yazıcı = turtle.Turtle()
yazıcı.hideturtle()
yazıcı.penup()
yazıcı.goto(0, 260)
yazıcı.color("white")
yazıcı.write(f"Skor: {skor}", align="center", font=("Arial", 24, "normal"))

# 4. Süre Yazıcısı
sure_yazıcı = turtle.Turtle()
sure_yazıcı.hideturtle()
sure_yazıcı.penup()
sure_yazıcı.goto(0, 220)
sure_yazıcı.color("yellow")

toplam_sure = 20
oyun_devam_ediyor = True

# Kaçış Fonksiyonu
def haraket_et():
    if oyun_devam_ediyor:
        x = random.randint(-300, 300)
        y = random.randint(-200, 200)
        k.goto(x, y)
        # Buradaki açıklama satırı hatası düzeltildi:
        ekran.ontimer(haraket_et, 800) # 800ms hızında kaçacak

# Tıklama Fonksiyonu
def yakaladim(x, y):
    global skor
    if oyun_devam_ediyor:
        skor += 1
        yazıcı.clear()
        yazıcı.write(f"Skor: {skor}", align="center", font=("Arial", 24, "normal"))

# Geri Sayım Fonksiyonu
def geri_say(zaman):
    global oyun_devam_ediyor
    sure_yazıcı.clear()

    if zaman > 0:
        sure_yazıcı.write(f"Süre: {zaman}", align="center", font=("Arial", 24, "normal"))
        ekran.ontimer(lambda: geri_say(zaman - 1), 1000)
    else:
        oyun_devam_ediyor = False
        k.hideturtle()
        sure_yazıcı.clear()
        sure_yazıcı.write("OYUN BİTTİ!", align="center", font=("Arial", 24, "bold"))

# --- MOTORU ÇALIŞTIR ---
k.onclick(yakaladim)
haraket_et()
geri_say(toplam_sure)

turtle.mainloop()