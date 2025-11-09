# Library Project — Django + Django REST Framework


**Django** va **Django REST Framework** asosidagi kutubxona tizimi. Kitoblar va foydalanuvchilar bilan ishlash uchun REST API mavjud.

---

## Technologies
- Django
- Django REST Framework
- SQLite

---
🖼 Skrinshotlar

Swagger sahifasi
![Swagger sahifasi](demo_images/library-project-swagger-1.png)

![swagger](demo_images/library-project-swagger-2.png)

---

⚙️ O‘rnatish va ishga tushirish


1. Repository’ni klonlash
```shell
git clone https://github.com/ulugbekbackend/Library_project_simple.git
```
```shell
cd Library_project_simple
```

2. Virtual environment yaratish va faollashtirish
```shell
python -m venv venv
```
```shell
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

3. Kerakli kutubxonalarni o‘rnatish
```shell
pip install -r requirements.txt
```

4. Migrations yaratish va qo‘llash:

```bash
python manage.py makemigrations
python manage.py migrate
```

5. SuperUser yaratish:

```bash
python manage.py createsuperuser
```

6. Serverni ishga tushirish:

```bash
python manage.py runserver
```

---

📌 Eslatma
- Loyihada ma’lumotlar **SQLite** bazasida saqlanadi (default).
- Boshqa baza (PostgreSQL, MySQL) ulash ham mumkin.

---
✍️ Muallif: [Ulug'bek Yo'ldoshev](https://ulugbekdev.uz/)
