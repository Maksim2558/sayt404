import random
from tkinter.messagebox import QUESTION

from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "1337322"
QUESTIONS_PER_TEST = 10


QUESTIONS = [
    {"text": "Кто главный герой серии The Legend of Zelda?",
     "options": ["Линк", "Зельда", "Ганон", "Эпона"], "answer": 0, "image": "zelda.jpg"},
    {"text": "Какая студия создала Minecraft?",
     "options": ["Mojang", "Valve", "Ubisoft", "Epic Games"], "answer": 0, "image": "minecraft.jpg"},
    {"text": "Кто этот персонаж?",
     "options": ["Луиджи", "Марио", "Варио", "Соник"], "answer": 1, "image": "mario.jpg"},
    {"text": "В какой игре есть летающий боевой автобус?",
     "options": ["PUBG", "Apex Legends", "Fortnite", "Warzone"], "answer": 2, "image": "fortnite.jpg"},
    {"text": "Как называется город в GTA V?",
     "options": ["Вайс-Сити", "Либерти-Сити", "Сан-Фиерро", "Лос-Сантос"], "answer": 3, "image": "gta5.jpg"},
    {"text": "Что это за покемон?",
     "options": ["Пикачу", "Чармандер", "Бульбазавр", "Мяут"], "answer": 0, "image": "pikachu.jpg"},
    {"text": "Как зовут главного героя Half-Life?",
     "options": ["Адам Дженсен", "Гордон Фриман", "Джон Прайс", "Адам смешер"], "answer": 1, "image": "half-life.jpg"},
    {"text": "Как зовут героиню Tomb Raider?",
     "options": ["Элли", "Марин Китагава", "Лара Крофт", "2B"], "answer": 2, "image": "lara-kroft.jpg"},
    {"text": "Как зовут главного героя серии Doom?",
     "options": ["Гордон Фриман", "Мастер Чиф", "Думгай", "Дюк Нюкем"], "answer": 2, "image": "Doom.jpg"},
    {"text": "Как зовут девочку, которую сопровождает Джоэл в The Last of Us?",
     "options": ["Тесс", "Элли", "Сара", "Мария"], "answer": 1, "image": "tlou.jpg"},
    {"text": "Как называется корпорация, создавшая вирус в Resident Evil?",
     "options": ["Aperture Science", "Black Mesa", "Umbrella", "Abstergo"], "answer": 2, "image": "umbrella.jpg"},
    {"text": "Что помогает герою Outlast видеть в темноте?",
     "options": ["Фонарик", "Зажигалка", "Камера с ночным видением", "Очки"], "answer": 2, "image": "outlast.jpg"},
    {"text": "Как зовут главного героя Cyberpunk 2077?",
     "options": ["Ви", "Джонни", "Джеки", "Панам"], "answer": 0, "image": "cyberpunk.jpg"},
    {"text": "Как называется город, где происходит действие Cyberpunk 2077?",
     "options": ["Неон-Сити", "Сайбер-Сити", "Найт-Сити", "Дарк-Сити"], "answer": 2, "image": "nayt-siti.jpg"},
    {"text": "Как зовут главного героя серии игр Metro?",
     "options": ["Дима", "Тимофей", "Артем", "Виталий"], "answer": 2, "image": "metro.jpg"},
    {"text": "В каком году была создана игра Tetris?",
     "options": ["1967", "1984", "2026", "1980"], "answer": 1, "image": "tetris.jpg"},
    {"text": "Как зовут главного героя в игре Ведьмак 3?",
     "options": ["Леон Кенеди", "Наим", "Геральт", "Цири"], "answer": 2, "image": "vedmak.jpg"},
    {"text": "Как называется карточная игра в Ведьмаке 3?",
     "options": ["Гвинт", "Таро", "Покер", "Дурак"], "answer": 0, "image": "gvint.jpg"},
    {"text": "Как зовут главного героя Silent Hill 2?",
    "options": ["Джеймс Сандерленд", "Гарри Мейсон", "Генри Тауншенд", "Алекс Шепард"], "answer": 0, "image": "silent-hill-2.jpg"},
    {"text": "Как называется монстр с огромным ножом и металлической пирамидой на голове в игре Silent Hill?",
    "options": ["Мясник", "Тиран", "Пирамидоголовый", "Немезис"], "answer": 2, "image": "piramida.jpg"},
    {"text": "Какая главная валюта в играх Fallout?",
    "options": ["Тенге", "Доллары", "Крышки", "Рубли"], "answer": 2, "image": "krishki.jpg"},
    {"text": "Как зовут главного героя GTA San Andreas?",
     "options": ["Томми Версетти", "Си-Джей", "Клод", "Тони Сиприани"], "answer": 1, "image": "gta.jpg"},
    {"text": "В какой банде состоит главный герой GTA San Andreas?",
     "options": ["Баллас", "Вагос", "Грув-стрит", "Триады"], "answer": 2, "image": "bands.jpg"},
    {"text": "Как называется культовая машина из игры NFS Most Wanted (2005)?",
     "options": ["Lamborghini Murcielago", "Porsche 911", "Ford Mustang", "BMW M3 GTR"], "answer": 3, "image": "nfs.jpg"},
    {"text": "Что убивает Огонь в игре «Огонь и Вода»?",
     "options": ["Лава", "Вода", "Шипы", "Ветер"], "answer": 1, "image": "fire-water.jpg"},
    {"text": "Какая жидкость опасна для обоих героев в «Огонь и Вода»?",
    "options": ["Вода", "Лава", "Зелёная жижа", "Кислота"], "answer": 2, "image": "kislota.png"},
]

@app.route("/")
def index():
    return render_template("index.html", total=min(QUESTIONS_PER_TEST, len(QUESTIONS)))


@app.route("/start")
def start():
    order = random.sample(range(len(QUESTIONS)), min(QUESTIONS_PER_TEST, len(QUESTIONS)))
    random.shuffle(order)
    session["order"] = order
    session["current"] = 0
    session["score"] = 0
    session["answers"] = []
    return redirect(url_for("question"))


@app.route("/question", methods=["GET", "POST"])
def question():
    if "current" not in session or "order" not in session:
        return redirect(url_for("index"))

    current = session["current"]
    order = session["order"]

    if current >= len(order):
        return redirect(url_for("result"))

    q = QUESTIONS[order[current]]

    if request.method == "POST":
        chosen = request.form.get("option")
        chosen = int(chosen) if chosen is not None else -1
        if chosen == q["answer"]:
            session["score"] += 1
        answers = session.get("answers", [])
        answers.append(chosen)
        session["answers"] = answers
        session["current"] = current + 1
        return redirect(url_for("question"))

    return render_template("question.html", q=q,
                           number=current + 1, total=len(order))


@app.route("/result")
def result():
    if "score" not in session or "order" not in session:
        return redirect(url_for("index"))

    order = session["order"]
    answers = session.get("answers", [])
    score = session["score"]
    total = len(order)
    percent = round(score / total * 100)

    details = []
    for idx, chosen in zip(order, answers):
        q = QUESTIONS[idx]
        details.append({
            "text": q["text"],
            "correct": q["options"][q["answer"]],
            "chosen": q["options"][chosen] if chosen >= 0 else "нет ответа",
            "ok": chosen == q["answer"],
        })

    return render_template("result.html", score=score, total=total,
                           percent=percent, details=details)


if __name__ == "__main__":
    app.run(debug=True)