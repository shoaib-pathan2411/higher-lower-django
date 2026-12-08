import json
import random
import sys
from django.conf import settings
from django.core.management import execute_from_command_line
from django.http import HttpResponse
from django.template import Context, Template
from django.urls import path

settings.configure(
    DEBUG=True,
    ROOT_URLCONF=__name__,
    SECRET_KEY="super-secret-key-for-higher-lower-day-7",
    TEMPLATES=[
        {
            "BACKEND": "django.template.backends.django.DjangoTemplates",
            "APP_DIRS": True,
        }
    ],
)

ITEMS = [
    {"name": "Instagram", "value": 2000, "unit": "M monthly active users", "category": "Social Platform"},
    {"name": "YouTube", "value": 2500, "unit": "M monthly active users", "category": "Video Platform"},
    {"name": "GitHub", "value": 100, "unit": "M+ developers", "category": "Developer Platform"},
    {"name": "Python", "value": 15, "unit": "M+ developers", "category": "Programming Language"},
    {"name": "Django", "value": 85, "unit": "k+ GitHub stars", "category": "Web Framework"},
    {"name": "Linux Kernel", "value": 35, "unit": "M+ lines of code", "category": "Operating System"},
    {"name": "Mount Everest", "value": 8849, "unit": "meters height", "category": "Natural Landmark"},
    {"name": "Burj Khalifa", "value": 828, "unit": "meters height", "category": "Architecture"},
    {"name": "Pacific Ocean", "value": 165, "unit": "M sq km area", "category": "Geography"},
    {"name": "Mars", "value": 687, "unit": "Earth days orbital period", "category": "Astronomy"},
]


def pick_pair(exclude_names=None):
    exclude_set = set(exclude_names or [])
    pool = [x for x in ITEMS if x["name"] not in exclude_set]
    if len(pool) < 2:
        pool = list(ITEMS)
    a, b = random.sample(pool, 2)
    return a, b


def higher_lower_view(request):
    item_a, item_b = pick_pair()
    score = 0
    game_over = False
    message = "Compare Item B against Item A: does Item B have a Higher or Lower value?"
    msg_type = "info"

    if request.method == "POST":
        action = request.POST.get("action", "guess")
        if action == "restart":
            item_a, item_b = pick_pair()
            score = 0
            game_over = False
            message = "New round started! Guess Higher or Lower for Item B."
            msg_type = "info"
        else:
            try:
                score = int(request.POST.get("score", "0"))
            except ValueError:
                score = 0

            raw_a = request.POST.get("item_a_json", "")
            raw_b = request.POST.get("item_b_json", "")
            try:
                prev_a = json.loads(raw_a)
                prev_b = json.loads(raw_b)
                choice = request.POST.get("choice", "higher")

                is_higher = prev_b["value"] >= prev_a["value"]
                guessed_higher = choice == "higher"

                if (guessed_higher and is_higher) or (not guessed_higher and not is_higher):
                    score += 1
                    item_a = prev_b
                    _, item_b = pick_pair(exclude_names=[item_a["name"]])
                    message = f"Correct! {prev_b['name']} ({prev_b['value']} {prev_b['unit']}) vs {prev_a['name']} ({prev_a['value']})."
                    msg_type = "win"
                else:
                    game_over = True
                    item_a = prev_a
                    item_b = prev_b
                    message = f"Wrong! {prev_b['name']} has {prev_b['value']} {prev_b['unit']}, while {prev_a['name']} has {prev_a['value']} {prev_a['unit']}."
                    msg_type = "lose"
            except (ValueError, TypeError, KeyError):
                item_a, item_b = pick_pair()
                message = "Session data reset. Try your next guess!"
                msg_type = "warn"

    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Higher Lower Game - Day 7 Django</title>
        <style>
            body { font-family: Arial, sans-serif; background: #0f172a; color: #f8fafc; text-align: center; margin-top: 45px; }
            .box { display: inline-block; background: #1e293b; padding: 32px; border-radius: 14px; width: 470px; box-shadow: 0 8px 25px rgba(0,0,0,0.45); border: 1px solid #334155; }
            h2 { color: #38bdf8; margin-top: 0; }
            .score { font-size: 17px; font-weight: bold; color: #fde68a; margin-bottom: 16px; }
            .card { background: #0f172a; border: 1px solid #334155; border-radius: 10px; padding: 16px; margin: 12px 0; }
            .tag { font-size: 12px; color: #94a3b8; text-transform: uppercase; letter-spacing: 1px; }
            .title { font-size: 21px; font-weight: bold; color: #f8fafc; margin: 6px 0; }
            .val { font-size: 18px; font-weight: bold; color: #6ee7b7; }
            .vs { font-weight: bold; color: #fbbf24; margin: 6px 0; }
            button { padding: 11px 20px; margin: 8px 5px 0 5px; border: none; border-radius: 8px; font-size: 15px; font-weight: bold; cursor: pointer; }
            .btn-high { background: #10b981; color: #052e16; }
            .btn-high:hover { background: #34d399; }
            .btn-low { background: #f59e0b; color: #1c1917; }
            .btn-low:hover { background: #fbbf24; }
            .btn-new { background: #3b82f6; color: #fff; }
            .btn-new:hover { background: #60a5fa; }
            .msg { margin-top: 18px; padding: 13px; border-radius: 8px; font-size: 14px; font-weight: bold; }
            .info { background: rgba(56, 189, 248, 0.2); color: #bae6fd; }
            .win { background: rgba(16, 185, 129, 0.25); color: #6ee7b7; }
            .lose { background: rgba(239, 68, 68, 0.25); color: #fca5a5; }
            .warn { background: rgba(245, 158, 11, 0.25); color: #fcd34d; }
        </style>
    </head>
    <body>
        <div class="box">
            <h2> Higher Lower Game</h2>
            <div class="score">Current Score: {{ score }}</div>

            <div class="card">
                <div class="tag">{{ item_a.category }}</div>
                <div class="title">{{ item_a.name }}</div>
                <div class="val">{{ item_a.value }} {{ item_a.unit }}</div>
            </div>

            <div class="vs">VS</div>

            <div class="card">
                <div class="tag">{{ item_b.category }}</div>
                <div class="title">{{ item_b.name }}</div>
                <div class="val">{% if game_over %}{{ item_b.value }} {{ item_b.unit }}{% else %}? {{ item_b.unit }}{% endif %}</div>
            </div>

            <form method="POST">
                {% csrf_token %}
                <input type="hidden" name="score" value="{{ score }}">
                <input type="hidden" name="item_a_json" value="{{ item_a_json }}">
                <input type="hidden" name="item_b_json" value="{{ item_b_json }}">

                {% if not game_over %}
                    <button type="submit" name="choice" value="higher" class="btn-high">Higher ⬆️</button>
                    <button type="submit" name="choice" value="lower" class="btn-low">Lower ⬇️</button>
                {% else %}
                    <button type="submit" name="action" value="restart" class="btn-new">Play Again</button>
                {% endif %}
            </form>

            <div class="msg {{ msg_type }}">{{ message }}</div>
        </div>
    </body>
    </html>
    """
    t = Template(html_content)
    c = Context({
        "score": score,
        "item_a": item_a,
        "item_b": item_b,
        "item_a_json": json.dumps(item_a),
        "item_b_json": json.dumps(item_b),
        "game_over": game_over,
        "message": message,
        "msg_type": msg_type,
        "request": request,
    })
    return HttpResponse(t.render(c))


urlpatterns = [
    path("", higher_lower_view),
]

if __name__ == "__main__":
    execute_from_command_line([sys.argv[0], "runserver"])