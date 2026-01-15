#
import sqlite3 as sql



boglanish = sql.connect('Hayvonlar.db')
boshruvchi = boglanish.cursor()

boshruvchi.execute("""create table if not exists hayvonlar(
id integer primary key autoincrement,
nom text not null,
tur text not null,
yosh integer,
ogirlik integer,
kategoriya text
)""")

hayvonlar = [
    ('Sher', 'Yirtqich', 5, 190, 'Sutemizuvchi'),
    ('Yo‘lbars', 'Yirtqich', 4, 220, 'Sutemizuvchi'),
    ('Bo‘ri', 'Yirtqich', 6, 50, 'Sutemizuvchi'),
    ('Tulki', 'Yirtqich', 3, 14, 'Sutemizuvchi'),
    ('Ayiq', 'Yirtqich', 7, 300, 'Sutemizuvchi'),
    ('Qoplon', 'Yirtqich', 5, 90, 'Sutemizuvchi'),
    ('Gepard', 'Yirtqich', 4, 72, 'Sutemizuvchi'),

    ('Ot', 'Uy hayvoni', 8, 400, 'Sutemizuvchi'),
    ('Sigir', 'Uy hayvoni', 6, 500, 'Sutemizuvchi'),
    ('Qo‘y', 'Uy hayvoni', 4, 70, 'Sutemizuvchi'),
    ('Echki', 'Uy hayvoni', 3, 55, 'Sutemizuvchi'),
    ('Tuya', 'Uy hayvoni', 10, 600, 'Sutemizuvchi'),
    ('It', 'Uy hayvoni', 5, 30, 'Sutemizuvchi'),
    ('Mushuk', 'Uy hayvoni', 3, 5, 'Sutemizuvchi'),

    ('Burgut', 'Yirtqich', 5, 6, 'Qush'),
    ('Lochin', 'Yirtqich', 4, 4, 'Qush'),
    ('Tovuq', 'Uy hayvoni', 2, 3, 'Qush'),
    ('O‘rdak', 'Uy hayvoni', 3, 5, 'Qush'),
    ('G‘oz', 'Uy hayvoni', 4, 7, 'Qush'),
    ('Qaldirg‘och', 'Yovvoyi', 1, 0.2, 'Qush'),

    ('Ilon', 'Yovvoyi', 4, 12, 'Sudralib yuruvchi'),
    ('Toshbaqa', 'Yovvoyi', 15, 200, 'Sudralib yuruvchi'),
    ('Kaltakesak', 'Yovvoyi', 2, 1, 'Sudralib yuruvchi'),
    ('Timsoh', 'Yirtqich', 12, 500, 'Sudralib yuruvchi'),
    ('Kobra', 'Yirtqich', 6, 8, 'Sudralib yuruvchi'),

    ('Qurbaqa', 'Yovvoyi', 1, 0.3, 'Amfibiya'),
    ('Salamandra', 'Yovvoyi', 2, 0.4, 'Amfibiya'),
    ('Aksolotl', 'Yovvoyi', 3, 0.25, 'Amfibiya'),
    ('Chig‘anoqbaqa', 'Yovvoyi', 4, 1.2, 'Amfibiya')
]


boshruvchi.executemany("""insert into hayvonlar(nom,tur,yosh,ogirlik,kategoriya) values(?,?,?,?,?)""",hayvonlar)




def add_animal(nom, tur, yosh, ogirlik, kategoriya):
    if len(nom) == 0:
        return False
    if yosh <= 0:
        return False
    if ogirlik <= 0:
        return False
    boshruvchi.execute("""
            INSERT INTO hayvonlar (nom, tur, yosh, ogirlik, kategoriya)
            VALUES (?,?,?,?,?)
            """, (nom, tur, yosh, ogirlik, kategoriya))
    print("Yangi hayvon ro'yxatga muvafaqiyatli qo'shildi")

# add_animal('sher','yirtqich',12,300,'sut emizuvchi')



def barcha_hayvonlar():
    boshruvchi.execute("""select * from hayvonlar""")
    h = boshruvchi.fetchall()
    print("""---------------------------------------------------------------------------\n|                         Hayvonlar Ro'yxati                              |\n---------------------------------------------------------------------------""")
    for i in h:
        print(f"| ID:{i[0]} | Nomi:{i[1]} | Turi:{i[2]} | Yoshi:{i[3]} | Og'irligi:{i[4]} | Kategoriya:{i[5]}|")

# barcha_hayvonlar()


def view_by_category(kategoriya):
    boshruvchi.execute("SELECT * FROM hayvonlar WHERE kategoriya = ? ORDER BY ogirlik DESC",(kategoriya,))
    natija = boshruvchi.fetchall()
    for i in natija:
        print(f"| ID:{i[0]} | Nomi:{i[1]} | Turi:{i[2]} | Yoshi:{i[3]} | Og'irligi:{i[4]} | Kategoriya:{i[5]}|")



# view_by_category('Sudralib yuruvchi')


def eng_ogir_hayvon():
    boshruvchi.execute("SELECT * FROM hayvonlar  ORDER BY ogirlik DESC LIMIT 1")
    natija = boshruvchi.fetchone()
    print("""     Eng Og'ir Hayvon         """)
    print(f"| Nomi:{natija[1]} | Og'irligi:{natija[4]} |")


# eng_ogir_hayvon()

def statistika():
    boshruvchi.execute("""select * from hayvonlar""")
    natija = boshruvchi.fetchall()
    print(
        """---------------------------------------------------------------------------\n|                        Barcha Hayvonlar Ro'yxati                              |\n---------------------------------------------------------------------------""")
    for i in natija:
        print(f"| ID:{i[0]} | Nomi:{i[1]} | Turi:{i[2]} | Yoshi:{i[3]} | Og'irligi:{i[4]} | Kategoriya:{i[5]}|")

    boshruvchi.execute("""select avg(yosh) from hayvonlar""")
    h = boshruvchi.fetchone()[0]
    print(f"\nO'rtacha yosh: {h}")

    boshruvchi.execute("""select avg(ogirlik) from hayvonlar""")
    k = boshruvchi.fetchone()[0]
    print(f"\nO'rtacha og'irlik: {k}\n")

    boshruvchi.execute("""select kategoriya,count(*) from hayvonlar GROUP BY kategoriya""")
    l = boshruvchi.fetchall()
    for i in l:
        print(f"{i[0]}: {i[1]} ta")


# statistika()
def menu():
    while True:
        print("""
        1. Hayvon qo'shish
        2. Barcha hayvonlar
        3. Kategoriya bo'yicha
        4. Eng og'ir hayvon
        5. Eng keksa hayvon
        6. Statistika
        7. Chiqish
        """)
        tt = int(input(">>>>>>"))
        if tt == 1:
            try:
                nom = input("Nomi: ")
                tur = input("Turi: ")
                yosh = int(input("Yoshi: "))
                ogir = int(input("Og'irlik: "))
                kategoriya = input("Kategoriya: ")
                if not nom.strip() or yosh <= 0 or ogir <= 0:
                    print("!Ma'lumotlar noto‘g‘ri kiritildi")
                    return
            except ValueError:
                print("!Ma'lumotlar to‘liq va to‘g‘ri kiritilishi kerak!")

            add_animal(nom,tur,yosh,ogir,kategoriya)


        elif tt == 2:
            barcha_hayvonlar()

        elif tt == 3:
            kk = input("Kategoriyani kirgazing: ")
            view_by_category(kk)

        elif tt == 4:
            eng_ogir_hayvon()

        elif tt == 5:
            boshruvchi.execute("SELECT * FROM hayvonlar  ORDER BY yosh DESC LIMIT 1")
            natija = boshruvchi.fetchone()
            print("""     Eng Qari Hayvon         """)
            print(f"| Nomi:{natija[1]} | Yoshi:{natija[3]} |")

        elif tt == 6:
            statistika()

        elif tt == 7:
            print("Menu tizimidan chiqildi!!")
            break

        else:
            print("Bunday bo'lim mavjud emas!!")


# if __name__ == '__main__':
#     menu()

# -----------------------------------------------------------------------------------------------------------------



boglanish = sql.connect('Uyinchi.db')
boshruvchi = boglanish.cursor()

boshruvchi.execute("""create table if not exists uyinchi(
id integer primary key autoincrement,
nom text not null,
holat text not null,
yosh integer,
oynalgan_oyinlar integer DEFAULT 0,
gollar integer,
assist integer
)
""")


futbolchilar = [
    ('Lionel Messi', 'Hujumchi', 36, 950, 820, 360),
    ('Cristiano Ronaldo', 'Hujumchi', 39, 1050, 870, 250),
    ('Neymar Jr', 'Hujumchi', 32, 750, 470, 290),
    ('Kylian Mbappe', 'Hujumchi', 25, 420, 310, 150),
    ('Erling Haaland', 'Hujumchi', 24, 280, 230, 60),
    ('Mohamed Salah', 'Hujumchi', 31, 620, 320, 140),
    ('Harry Kane', 'Hujumchi', 30, 650, 380, 90),
    ('Robert Lewandowski', 'Hujumchi', 35, 780, 520, 120),

    ('Kevin De Bruyne', 'Yarim himoyachi', 33, 650, 150, 310),
    ('Luka Modric', 'Yarim himoyachi', 38, 850, 120, 140),
    ('Toni Kroos', 'Yarim himoyachi', 34, 750, 110, 180),
    ('Bruno Fernandes', 'Yarim himoyachi', 30, 500, 160, 140),
    ('Jude Bellingham', 'Yarim himoyachi', 21, 220, 85, 60),
    ('Pedri', 'Yarim himoyachi', 21, 180, 25, 40),
    ('Bernardo Silva', 'Yarim himoyachi', 29, 520, 95, 130),

    ('Virgil van Dijk', 'Himoyachi', 32, 600, 55, 20),
    ('Sergio Ramos', 'Himoyachi', 37, 780, 105, 40),
    ('Ruben Dias', 'Himoyachi', 27, 420, 25, 10),
    ('Achraf Hakimi', 'Himoyachi', 25, 360, 45, 60),
    ('Joao Cancelo', 'Himoyachi', 30, 520, 40, 85),
    ('Trent Alexander-Arnold', 'Himoyachi', 25, 380, 25, 95),

    ('Manuel Neuer', 'Darvozabon', 38, 750, 5, 10),
    ('Alisson Becker', 'Darvozabon', 31, 520, 1, 5),
    ('Ederson Moraes', 'Darvozabon', 30, 480, 3, 15),
    ('Gianluigi Donnarumma', 'Darvozabon', 25, 380, 0, 2),
    ('Thibaut Courtois', 'Darvozabon', 32, 550, 0, 1),
    ('Jan Oblak', 'Darvozabon', 31, 600, 0, 0),
    ('Marc-Andre ter Stegen', 'Darvozabon', 32, 520, 1, 4)
]

boshruvchi.executemany("""
INSERT INTO uyinchi
(nom, holat, yosh, oynalgan_oyinlar, gollar, assist)
VALUES (?,?,?,?,?,?)
""", futbolchilar)





def add_player(nom,holat,yosh):
    boshruvchi.execute("insert into uyinchi(nom,holat,yosh) values(?,?,?)",(nom,holat,yosh))
    print("O'yinchi ro'yxatga qo'shildi")


# add_player('Jan Oblak','Darvozabon',31)


def update_stats(id, gollar=0, assist=0, games=1):
        boshruvchi.execute("""
        UPDATE uyinchi SET oynalgan_oyinlar = oynalgan_oyinlar + ?,gollar = gollar + ?,assist = assist + ?
        WHERE id = ?""", (games, gollar, assist, id))
        print("Malumotlar yangilandi")



# update_stats(1,22,77,55)

def top_score():
    boshruvchi.execute("""
    SELECT * FROM uyinchi
    ORDER BY gollar DESC
    LIMIT 10
    """)
    natija = boshruvchi.fetchall()

    print("🏆 TOP 10 eng ko‘p gol urgan o‘yinchilar:")
    for i in natija:
        print(f"ID: {i[0]} | Ismi: {i[1]} | Holati: {i[2]} | Yoshi: {i[3]} | O'ynalga_oyinlar: {i[4]} | Gollar: {i[5]} | Assistlar: {i[6]} ")

# top_score()


def top_asister():
    boshruvchi.execute("""SELECT * FROM uyinchi ORDER BY assist DESC LIMIT 10""")
    natija = boshruvchi.fetchall()

    print("🏆 TOP 10 eng ko‘p assist qilgan o‘yinchilar:")
    for i in natija:
        print(f"ID: {i[0]} | Ismi: {i[1]} | Holati: {i[2]} | Yoshi: {i[3]} | O'ynalga_oyinlar: {i[4]} | Gollar: {i[5]} | Assistlar: {i[6]} ")

# top_asister()


def player_rating():
    boshruvchi.execute("""
    SELECT 
        nom,
        holat,
        gollar,
        assist,
        oynalgan_oyinlar,
        ROUND((gollar * 3.0 + assist * 2.0) / oynalgan_oyinlar, 2) AS rating
    FROM uyinchi
    WHERE oynalgan_oyinlar >= 5
    ORDER BY rating DESC
    """)

    natija = boshruvchi.fetchall()

    print("⭐ O'yinchilar reytingi (kamida 5 o'yin):")
    for i in natija:
        print(
            f"Ismi: {i[0]} | "
            f"Holati: {i[1]} | "
            f"Gollar: {i[2]} | "
            f"Assistlar: {i[3]} | "
            f"O‘yinlar: {i[4]} | "
            f"Reyting: {i[5]}"
        )

# player_rating()


def position_statistics():
    boshruvchi.execute("""
    SELECT 
        holat,
        COUNT(*) AS oyinchi_soni,
        ROUND(AVG(gollar), 2) AS ortacha_gol,
        ROUND(AVG(assist), 2) AS ortacha_assist,
        (SELECT nom FROM uyinchi u2 WHERE u2.holat = u1.holat AND u2.oynalgan_oyinlar >= 5 ORDER BY (u2.gollar * 3.0 + u2.assist * 2.0) / u2.oynalgan_oyinlar DESC LIMIT 1) AS eng_yaxshi_oyinchi FROM uyinchi u1
    WHERE oynalgan_oyinlar >= 5
    GROUP BY holat
    """)

    natija = boshruvchi.fetchall()

    print("Pozitsiyalar bo‘yicha statistika:")
    for i in natija:
        print(
            f"\nPozitsiya: {i[0]}"
            f"\n - O‘yinchilar soni: {i[1]}"
            f"\n - O‘rtacha gollar: {i[2]}"
            f"\n - O‘rtacha assistlar: {i[3]}"
            f"\n - Eng yaxshi o‘yinchi: {i[4]}"
        )

# position_statistics()


def menu_tizimi():
    while True:
        print("""
        1. O'yinchi qo'shish
        2. Statistika yangilash
        3. Top bombardirlar
        4. Top paschilar
        5. Pozitsiya statistikasi
        6. Barcha o'yinchilar
        7. Chiqish
        """)

        ttt = int(input(">>>>> "))

        if ttt == 1:
            try:
                nom = input("Nom: ")
                holat = input("Holat: ")
                yosh = int(input("Yosh: "))

                if not nom.strip() or not holat.strip() or yosh <= 0:
                    print("!Ma'lumotlar noto‘g‘ri kiritildi")
                    return

                add_player(nom, holat, yosh)
                print("O'yinchi muvaffaqiyatli qo‘shildi")

            except ValueError:
                print("!Ma'lumotlar to‘liq va to‘g‘ri kiritilishi kerak!")

        elif ttt == 2:
            try:
                id = int(input("Id: "))
                gollar = int(input("Gollar: "))
                asists = int(input("Asistlar: "))
                oyinlar = int(input("O'ynalgan o'yinlar: "))

                if id <= 0 or gollar < 0 or asists < 0 or oyinlar <= 0:
                    print("!Ma'lumotlar noto‘g‘ri kiritildi")
                    return

                update_stats(id, gollar, asists, oyinlar)
                print("Statistika muvaffaqiyatli yangilandi")

            except ValueError:
                print("!Ma'lumotlar faqat son ko‘rinishida kiritilishi kerak!")


        elif ttt == 3:
          top_score()

        elif ttt == 4:
            top_asister()

        elif ttt == 5:
            position_statistics()

        elif ttt == 6:
            boshruvchi.execute("""select * from uyinchi""")
            nn = boshruvchi.fetchall()
            for i in nn:
                print(f"ID: {i[0]} | Ismi: {i[1]} | Holati: {i[2]} | Yoshi: {i[3]} | O'ynalga_oyinlar: {i[4]} | Gollar: {i[5]} | Assistlar: {i[6]} ")
        elif ttt == 7:
            print("Menu tizimi to'xtadi")
            break
        else:
            print("bunday bo'lim mavjud emas")
#
# if __name__ == '__main__':
#     menu_tizimi()

# ----------------------------------------------------------------------------------------------------------------------------------------
# 3-misol




boglanish = sql.connect('Moliya.db')
boshqaruvchi = boglanish.cursor()

boshqaruvchi.execute("""create table if not exists tranzaktion(
id integer primary key autoincrement,
nom text not null,
summa integer,
kategoriya text not null,
tur text,
vaqt text
)
""")


mahsulotlar = [
    ("Olma", 6000, "Meva", "Foydalanish", 8),
    ("Benzin", 75000, "Transport", "Mashina", 7),
    ("Internet", 120000, "Xizmat", "Telefon", 1),
    ("Non", 3000, "Oziq-ovqat", "Foydalanish", 9),
    ("Sut", 8000, "Ichimlik", "Foydalanish", 10),
    ("Kiyim", 250000, "Kiyim-kiyim", "Shaxsiy", 14),
    ("Choy", 20000, "Ichimlik", "Foydalanish", 11),
    ("Yog‘", 25000, "Oziq-ovqat", "Tayyorlash", 12),
    ("Telefon quvvatlantirish", 50000, "Xizmat", "Telefon", 15),
    ("Mashina yuvish", 30000, "Xizmat", "Mashina", 18),
    ("Apelsin", 7000, "Meva", "Foydalanish", 9),
    ("Uzum", 9000, "Meva", "Foydalanish", 10),
    ("Makaron", 11000, "Oziq-ovqat", "Tayyorlash", 8),
    ("Kola", 9000, "Ichimlik", "Foydalanish", 12),
    ("Suv", 4000, "Ichimlik", "Foydalanish", 7),
    ("Un", 13000, "Oziq-ovqat", "Tayyorlash", 13),
    ("Go‘sht", 85000, "Oziq-ovqat", "Tayyorlash", 6),
    ("Tuxum", 1500, "Oziq-ovqat", "Tayyorlash", 8),
    ("Yogurt", 6000, "Ichimlik", "Foydalanish", 9),
    ("Pishloq", 45000, "Oziq-ovqat", "Tayyorlash", 10),
    ("Avtobus bileti", 12000, "Transport", "Sayohat", 13),
    ("Mandarin", 8000, "Meva", "Foydalanish", 9),
    ("Kofe", 30000, "Ichimlik", "Foydalanish", 7),
    ("Kartoshka", 5000, "Oziq-ovqat", "Tayyorlash", 11),
    ("Sabzi", 3000, "Oziq-ovqat", "Tayyorlash", 12),
    ("Baliq", 60000, "Oziq-ovqat", "Tayyorlash", 8),
    ("Chorva go‘shti", 90000, "Oziq-ovqat", "Tayyorlash", 6),
    ("Pomidor", 4000, "Oziq-ovqat", "Tayyorlash", 10),
    ("Bodring", 3500, "Oziq-ovqat", "Tayyorlash", 11),
    ("Limons", 5000, "Meva", "Foydalanish", 9)
]




boshqaruvchi.executemany("INSERT INTO tranzaktion(nom,summa,kategoriya,tur,vaqt) VALUES (?,?,?,?,?)",mahsulotlar)




def add_expense(nom, summa, kategoriya):
    if summa <= 0:
        print("❌ Xato! Summa 0 dan katta bo‘lishi kerak.")
        return False
    if not nom.strip():
        print("❌ Xato! Nom bo‘sh bo‘lmasligi kerak.")
        return False
    if not kategoriya.strip():
        print("❌ Xato! Kategoriya bo‘sh bo‘lmasligi kerak.")
        return False

    tur = 'Harajat'
    boshqaruvchi.execute(
        "INSERT INTO tranzaktion(nom, summa, kategoriya, tur, vaqt) VALUES (?, ?, ?, ?, datetime('now'))",(nom, summa, kategoriya, tur))
    boshqaruvchi.connection.commit()
    print(f"Harajat qo‘shildi: {nom} - {summa} so‘m ({kategoriya})")
    return True

# add_expense("Bodring",2345,'sabzavot')



def add_income(nom, summa):
    if summa <= 0:
        print("❌ Xato! Summa 0 dan katta bo‘lishi kerak.")
    if not nom.strip():
        print("❌ Xato! Nom bo‘sh bo‘lmasligi kerak.")
    tur = 'Daromad'
    kategoriya = 'Daromad'

    boshqaruvchi.execute("INSERT INTO tranzaktion(nom, summa, kategoriya, tur, vaqt) VALUES (?, ?, ?, ?, datetime('now'))",(nom, summa, kategoriya, tur))
    print(f"Daromad qo‘shildi: {nom} - {summa} so‘m")


# add_income('badring',12345)


def view_all_transactions():
    boshqaruvchi.execute("""select * from tranzaktion order by vaqt desc""")
    natija = boshqaruvchi.fetchall()
    for i in natija:
        print(f"Id: {i[0]} | Nomi: {i[1]} | Summa: {i[2]} | Kategoriya: {i[3]} | Tur: {i[4]} | Vaqt: {i[5]} |")


# view_all_transactions()


def category_analysis():

    boshqaruvchi.execute("SELECT SUM(summa) FROM tranzaktion")
    total_sum = boshqaruvchi.fetchone()[0] or 0

    if total_sum == 0:
        print("Tranzaksiyalar mavjud emas.")
        return
    boshqaruvchi.execute("""
        SELECT kategoriya, COUNT(*), SUM(summa)
        FROM tranzaktion
        GROUP BY kategoriya
        ORDER BY SUM(summa) DESC
    """)
    rows = boshqaruvchi.fetchall()

    print("\n Kategoriya bo'yicha tahlil")
    print(f"{'Kategoriya':<15} {'Tranzaksiyalar':<15} {'Jami summa':<15} {'Foiz (%)':<10}")
    print("-"*60)
    for kategoriya, count, summa in rows:
        foiz = (summa / total_sum) * 100
        print(f"{kategoriya:<15} {count:<15} {summa:<15,.0f} {foiz:<10.2f}")

# category_analysis()





def balance_calculator():
    boshqaruvchi.execute("SELECT SUM(summa) FROM tranzaktion WHERE tur='Daromad'")
    total_income = boshqaruvchi.fetchone()[0] or 0

    boshqaruvchi.execute("SELECT SUM(summa) FROM tranzaktion WHERE tur='Harajat'")
    total_expense = boshqaruvchi.fetchone()[0] or 0

    balance = total_income - total_expense

    print("\nUmumiy balans:")
    print("Jami daromadlar :", total_income)
    print("Jami harajatlar :", total_expense)
    print("Balans          :", balance)

# balance_calculator()

# ===============================================================================================================================
# bonus vazifa


boglanish = sql.connect('Maxsulotlar.db')
boshqaruvchi = boglanish.cursor()

boshqaruvchi.execute("""create table if not exists maxsulotlar(
id integer primary key autoincrement,
nom text not null,
kategoriya text not null,
narx int,
soni int
)""")

boshqaruvchi.execute("""insert into maxsulotlar(nom,kategoriya,narx,soni) values("telefon","eletrtexnika",234567,23456)""")


mahsulotlar = [
    ('Olma', 'Meva', 6000, 20),
    ('Banan', 'Meva', 12000, 15),
    ('Non', 'Oziq-ovqat', 3000, 50),
    ('Sut', 'Ichimlik', 8000, 30),
    ('Guruch', 'Oziq-ovqat', 15000, 25),
    ('Shakar', 'Oziq-ovqat', 10000, 18),
    ('Choy', 'Ichimlik', 20000, 10),
    ('Yog‘', 'Oziq-ovqat', 25000, 12),
    ('Tuz', 'Oziq-ovqat', 2000, 40),
    ('Qahva', 'Ichimlik', 30000, 8),
    ('Apelsin', 'Meva', 7000, 22),
    ('Uzum', 'Meva', 9000, 19),
    ('Makaron', 'Oziq-ovqat', 11000, 35),
    ('Kola', 'Ichimlik', 9000, 28),
    ('Suv', 'Ichimlik', 4000, 60),
    ('Un', 'Oziq-ovqat', 13000, 26),
    ('Go‘sht', 'Oziq-ovqat', 85000, 14),
    ('Tuxum', 'Oziq-ovqat', 1500, 100),
    ('Yogurt', 'Ichimlik', 6000, 20),
    ('Pishloq', 'Oziq-ovqat', 45000, 9)
]



boshqaruvchi.executemany("""insert into maxsulotlar(nom,kategoriya,narx,soni) values(?,?,?,?)""",mahsulotlar)


def eng_katta_harajatlar_5():
    boshqaruvchi.execute("""
        SELECT nom, kategoriya, narx, soni, narx*soni AS harajat
        FROM maxsulotlar
        ORDER BY harajat DESC
        LIMIT 5
    """)
    top_expenses = boshqaruvchi.fetchall()
    print("\nTop 5 eng katta harajatlar:")
    for i in top_expenses:
        print(f"{i[0]} | {i[1]} | Narx: {i[2]} | Soni: {i[3]} | Harajat: {i[4]}")

# eng_katta_harajatlar_5()



def eng_kichkina_harajatlar_5():
    boshqaruvchi.execute("""
        SELECT nom, kategoriya, narx, soni, narx*soni AS harajat
        FROM maxsulotlar
        ORDER BY harajat 
        LIMIT 5
    """)
    top_expenses = boshqaruvchi.fetchall()
    print("\nTop 5 eng kichkina harajatlar:")
    for i in top_expenses:
        print(f"{i[0]} | {i[1]} | Narx: {i[2]} | Soni: {i[3]} | Harajat: {i[4]}")




# eng_kichkina_harajatlar_5()

def ortacha_xarajat():
    boshqaruvchi.execute("""SELECT AVG(narx*soni) FROM maxsulotlar""")
    avg_expense = boshqaruvchi.fetchone()[0] or 0
    print(f"\nO'rtacha harajat: {avg_expense}")


ortacha_xarajat()




