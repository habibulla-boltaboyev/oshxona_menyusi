menyu = {"osh": 28000, "lag'mon": 26000, "manti": 25000,}
def menyuni_korsat():
    for taom, narx in menyu.items():
        print(f"{taom}: {narx} so'm")
def taom_qosh(nomi, narx):
    menyu[nomi.lower()] = narx
def hisobla(buyurtmalar):
    jami = 0
    for taom in buyurtmalar:
        jami += menyu.get(taom.lower(), 0)
    return jami
def chegirmali_narx(summa, foiz):
    return int(summa * (1 - foiz / 100))
def chek_chiqar(buyurtmalar, foiz=0):
    """Buyurtma chekini chiqaradi va to'lanadigan summani qaytaradi. Buyurtmalar - taom nomlari ro'yxati, foiz - chegirma (0-100).
    Menyuda yo'q taom hisobga qo'shilmaydi va alohida ko'rsatiladi.
    """
    print("-------- CHEK --------")
    for taom in buyurtmalar:
        narx = menyu.get(taom.lower())
        if narx is None:
            print(f"{taom}: menyuda yo'q")
        else:
            print(f"{taom}: {narx} so'm")
    jami = hisobla(buyurtmalar)
    tolov = chegirmali_narx(jami, foiz)
    print("----------------------")
    print(f"Jami: {jami} so'm")
    print(f"Chegirma: {foiz}%")
    print(f"To'lov: {tolov} so'm")
    return tolov
if __name__ == "__main__":
    chek_chiqar(["Osh", "Manti", "Somsa"], 10)