import cv2
import numpy as np
from tkinter import filedialog, Tk

MOD_ORIGINAL, MOD_GRI, MOD_BULANIK, MOD_NESNE, MOD_THRESHOLD= 0,1,2,3,4

class GorselIslemci:
    
    def __init__(self): 
        self.blur_boyut= 15
        
    def gri_tonlama(self, goruntu):
        gri = cv2.cvtColor(goruntu, cv2.COLOR_BGR2GRAY)
        return cv2.cvtColor(gri, cv2.COLOR_GRAY2BGR)
    def bulaniklastir(self, goruntu):
        if self.blur_boyut %2==0:
           self.blur_boyut +=1
        return cv2.GaussianBlur(goruntu, (self.blur_boyut, self.blur_boyut),0)
    def insan_tespit_et(self, goruntu):
        try:
           yuz_cascade= cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
           gri = cv2.cvtColor(goruntu, cv2.COLOR_BGR2GRAY)
           yuzler = yuz_cascade.detectMultiScale(gri, 1.1, 4)
           sonuc = goruntu.copy()
           for(x,y,w,h) in yuzler:
               cv2.rectangle(sonuc, (x,y), (w+x ,y+h), (0,255,0),2)
               cv2.putText(sonuc, "yuz", (x,y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)
                     
           if len(yuzler) ==0:
                _, thres = cv2.threshold(gri,127,255, cv2.THRESH_BINARY)
                konturlar,_ = cv2.findContours(thres,cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                for kontur in konturlar:
                    alan = cv2.contourArea(kontur)
                    if alan>1000:
                        x,y,w,h = cv2.boundingRect(kontur)
                        if h > w * 1.13:
                             cv2.rectangle(sonuc, (x,y), (w+x ,y+h), (0,255,0),2)
                             cv2.putText(sonuc, "nesne", (x,y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)
           return sonuc
        except:
            gri = cv2.cvtColor(goruntu, cv2.COLOR_BGR2GRAY)
            _, thres = cv2.threshold(gri,127,255, cv2.THRESH_BINARY)
            konturlar,_ = cv2.findContours(thres,cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            sonuc= goruntu.copy()
            
            for kontur in konturlar:
                    alan = cv2.contourArea(kontur)
                    if alan>1000:
                        x,y,w,h = cv2.boundingRect(kontur)
                        if h > w * 1.13:
                             cv2.rectangle(sonuc, (x,y), (w+x ,y+h), (0,255,0),2)
                             cv2.putText(sonuc, "nesne", (x,y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)
            return sonuc
                
    def esik_deger(self, goruntu):
        gri = cv2.cvtColor(goruntu, cv2.COLOR_BGR2GRAY)
        _, thresh = cv2.threshold(gri , 127, 255, cv2.THRESH_BINARY)
        return cv2.cvtColor(thresh, cv2.COLOR_GRAY2BGR)
    
    
    def isle(self, goruntu, mod):
        if mod == MOD_ORIGINAL:
             return goruntu
             
        elif mod == MOD_GRI:
             return self.gri_tonlama(goruntu)
             
        elif mod == MOD_BULANIK:
            return self.bulaniklastir(goruntu)
        
        elif mod == MOD_NESNE:
            return self.insan_tespit_et(goruntu)
        
        elif mod == MOD_THRESHOLD:
            return self.esik_deger(goruntu)
            
            
#şimdiye kadar abv

class KameraYoneticisi:
    def __init__(self):
            self.kamera=None
            self.aktif=False
    def ac(self, kamera_id=0):
        try:
            self.kamera= cv2.VideoCapture(kamera_id)
            self.aktif= self.kamera.isOpened()
            return self.aktif
        except:
            return False
        
    def kapat(self):
        if self.kamera:
            self.kamera.release()
            self.aktif = False
    def oku (self):
        if self.kamera and self.aktif:
            return self.kamera.read()
        return False,None
def goruntu_yukle(dosya_yolu):
        goruntu = cv2.imread(dosya_yolu, cv2.IMREAD_COLOR)
        if goruntu is None:
            print("görüntü yüklenemedi")
        return goruntu
def buton_ciz(goruntu, x,y,w,h, metin, aktif=False):
        renk= (0,255,0) if aktif else (100,100,100)
        cv2.rectangle(goruntu,(x,y), (x+w, y+h) ,renk,-1)
        cv2.rectangle(goruntu, (x,y), (x+w, y+h) , (255,255,255),2)
        (text_w, text_h),_ = cv2.getTextSize(metin,cv2.FONT_HERSHEY_COMPLEX, 0.5,2)
        text_x = x+ (w- text_w) // 2
        text_y = y + (h + text_h) // 2
        
        cv2.putText(goruntu,metin, (text_x,text_y),cv2.FONT_HERSHEY_COMPLEX,0.5, (255,255,255),2)


kamera_modu = False
kamera = None
aktif_mod = MOD_ORIGINAL
goruntu_boyutu = None

def mouse_callback(event,x,y,flags,param):
    global kamera_modu, kamera, aktif_mod, goruntu_boyutu
    if event == cv2.EVENT_LBUTTONDOWN:
        if 10 <= x <= 160 and 10 <= y <=50:
            if kamera_modu:
                kamera.kapat()
                kamera_modu = False
                print("kamera kapatildi")
            else:
                if kamera and kamera.ac(0):
                    kamera_modu=True
                    print("kamera acıldı")
                else:
                    print("kamera acılamadı")
        if goruntu_boyutu:
            h = goruntu_boyutu[0]
            buton_genislik = 120
            buton_yukseklik=40
            buton_y = h- buton_yukseklik - 10
            if  10 <= x <= 10 + buton_genislik and buton_y <=y + buton_yukseklik:
                aktif_mod = MOD_ORIGINAL
            elif 130 <= x <= 130 + buton_genislik and buton_y <=y + buton_yukseklik:
                aktif_mod = MOD_GRI
            elif 260 <= x <= 260 + buton_genislik and buton_y <=y + buton_yukseklik:
                aktif_mod = MOD_BULANIK
            elif 390 <= x <= 390 + buton_genislik and buton_y <=y + buton_yukseklik:
                aktif_mod = MOD_NESNE
            elif 520 <= x <= 520 + buton_genislik and buton_y <=y + buton_yukseklik:
                aktif_mod = MOD_THRESHOLD
                


def gui_ana():
    global kamera_modu, kamera, aktif_mod, goruntu_boyutu
    
    islemci = GorselIslemci()
    kamera = KameraYoneticisi()
    goruntu = None
    
    mod_islemcileri = ["ORIGINAL","GRI","BULANIK","NESNE","THRESHOLD"]
    
    pencere_adi = "Gorsel Isleme"
    cv2.namedWindow(pencere_adi, cv2.WINDOW_NORMAL)
    cv2.setMouseCallback(pencere_adi, mouse_callback)
    print("F: DOSYA, S: kAYDET, ESC: CIK, İSLEMLER = BUTONLAR")
    
    while True:
        if kamera_modu and kamera.aktif:
            ret, frame = kamera.oku()
            if ret:
                goruntu = frame
            else:
                kamera.kapat()
                kamera_modu = False
        if goruntu is not None:
            goruntu= cv2.resize(goruntu, (800,600))
            # --- Kare ekleme kısmı buraya eklendi ---
            # Önce her zaman yüz tespitini yapıp kareleri çiziyoruz
            islenmis = islemci.insan_tespit_et(goruntu.copy())
            
            # Sonra seçili olan modu (GRI, BULANIK vs.) bu kareli resmin üzerine uyguluyoruz
            # Eğer mod zaten NESNE ise, yukarıda zaten yapıldığı için tekrar yapmaya gerek yok
            if aktif_mod != MOD_NESNE:
                islenmis = islemci.isle(islenmis, aktif_mod)
            # ---------------------------------------
            
            goruntu_boyutu = islenmis.shape[:2]
            buton_metni = "kamera kapat" if kamera_modu else "kamera ac"
            buton_ciz(islenmis,10,10,150,40 , buton_metni, kamera_modu)
            
            #mod butonlarını çizmeye başlıyoruz
            buton_genislik = 120
            buton_yukseklik = 40
            buton_y = islenmis.shape[0]-buton_yukseklik-10
            
            buton_ciz(islenmis,10,buton_y, buton_genislik,buton_yukseklik, "ORIGINAL", aktif_mod == MOD_ORIGINAL)
            buton_ciz(islenmis,140,buton_y, buton_genislik,buton_yukseklik, "GRI", aktif_mod == MOD_GRI)
            buton_ciz(islenmis,270,buton_y, buton_genislik,buton_yukseklik, "BULANIK", aktif_mod == MOD_BULANIK)
            buton_ciz(islenmis,400,buton_y, buton_genislik,buton_yukseklik, "NESNE", aktif_mod == MOD_NESNE)
            buton_ciz(islenmis,530,buton_y, buton_genislik,buton_yukseklik, "THRESHOLD", aktif_mod == MOD_THRESHOLD)
            
            cv2.putText(islenmis, f"aktif mod: {mod_islemcileri[aktif_mod]}", (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)
            cv2.putText(islenmis, "F: DOSYA, S: KAYDET, ESC CIKIS", (10,100), cv2.FONT_HERSHEY_SIMPLEX, 0.7,(0,255,0), 2)
            cv2.imshow(pencere_adi,islenmis)
        else:
            bos_ekran = np.zeros((480,640,3), dtype=np.uint8)
            buton_ciz(bos_ekran,10,10,150,40, "kamera ac", False)
            cv2.putText(bos_ekran, "F:DOSYA, S:KAYDET , ESC:CIKIS", (150,240),cv2.FONT_HERSHEY_SIMPLEX, 0.7,(0,255,0), 2)
            cv2.imshow(pencere_adi,bos_ekran)
            
        tus =  cv2.waitKey(1) & 0xFF
        
        if tus == 27:
            break
        elif tus == ord('f') or tus == ord ('F'):
            root = Tk()
            root.withdraw()
            dosya_yolu= filedialog.askopenfilename(
                title ="görüntü sec",
                filetypes =[("Resimler", "*.jpg *.png *.jpeg" ) , ("Tümü","*.*")]
                )
            root.destroy()
            if dosya_yolu:
                if kamera_modu:
                    kamera.kapat()
                    kamera_modu = False
                goruntu = goruntu_yukle(dosya_yolu)
        elif tus == ord ('s') or tus == ord('S'):
            if goruntu is not None:
                root = Tk()
                root.withdraw()
                kayit_yolu = filedialog.asksaveasfilename(
                    title ="KAYDET",
                    defaultextension = ".jpg",
                    filetypes=[("JPEG","*.jpg"),("PNG","*.png")]
                )
                root.destroy()
                if kayit_yolu:
                    # Kayıt ederken de kareleri korumak için aynı mantığı kullanıyoruz
                    islenmis_son = islemci.insan_tespit_et(goruntu.copy())
                    if aktif_mod != MOD_NESNE:
                        islenmis_son = islemci.isle(islenmis_son, aktif_mod)
                    cv2.imwrite(kayit_yolu,islenmis_son)
                    print("kaydedildi")
    if kamera_modu:
        kamera.kapat()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    try:
        gui_ana()
    except KeyboardInterrupt:
        print("program kapatıldı")
    except Exception as e:
        print(f"Hata: {e}")