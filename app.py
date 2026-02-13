from flask import Flask, render_template_string

app = Flask(__name__)

# --- قاعدة بيانات المباريات الأربع التي تم تحليلها ---
matches = [
    {
        "league": "Bundesliga - Germany",
        "home": "Borussia Dortmund", "away": "Mainz 05",
        "h_pts": 48, "a_pts": 21,
        "h2h_wins": "21/35", "avg_goals": 2.74,
        "odds_win": 1.51, "odds_over": 1.48,
        "trend": "دورتومند لم يهزم في 14 مباراة وسجل في آخر 21 مباراة متتالية.",
        "prediction": "فوز صريح لدورتموند (نسبة الثقة 85%)",
        "color": "#facc15" # أصفر
    },
    {
        "league": "La Liga - Spain",
        "home": "Elche CF", "away": "CA Osasuna",
        "h_pts": 24, "a_pts": 29,
        "h2h_wins": "8 تعادلات", "avg_goals": 2.15,
        "odds_win": 2.41, "odds_over": 2.05,
        "trend": "إلتشي سجل في آخر 7 مباريات على أرضه وجميع مبارياته الأخيرة BTTS.",
        "prediction": "تعادل أو فوز صعب لأوساسونا / خيار BTTS قوي",
        "color": "#00835d" # أخضر
    },
    {
        "league": "Ligue 1 - France",
        "home": "PSG", "away": "Rennes",
        "h_pts": 51, "a_pts": 31,
        "h2h_wins": "21/37", "avg_goals": 2.78,
        "odds_win": 1.40, "odds_over": 1.36,
        "trend": "باريس أداء ممتاز خارج أرضه ورين يعاني هجومياً مؤخراً.",
        "prediction": "فوز باريس سان جيرمان (نسبة الثقة 75%)",
        "color": "#004170" # أزرق
    },
    {
        "league": "Ligue 1 - France",
        "home": "Monaco", "away": "Nantes",
        "h_pts": 28, "a_pts": 14,
        "h2h_wins": "17/27", "avg_goals": 2.89,
        "odds_win": 1.47, "odds_over": 1.55,
        "trend": "موناكو حافظ على نظافة شباكه في 3 من آخر 5 مباريات واكتساح تاريخي لنانت.",
        "prediction": "أفضلية هجومية كاسحة لموناكو (نسبة الثقة 80%)",
        "color": "#ef4444" # أحمر
    }
]

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <title>Oracle AI Dashboard</title>
    <style>
        body { background: #0f172a; color: white; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; padding: 20px; }
        .container { max-width: 1000px; margin: auto; }
        .header { text-align: center; margin-bottom: 40px; border-bottom: 2px solid #38bdf8; padding-bottom: 10px; }
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(450px, 1fr)); gap: 25px; }
        .match-card { background: #1e293b; border-radius: 20px; border: 1px solid #334155; overflow: hidden; transition: 0.3s; }
        .match-card:hover { transform: translateY(-5px); border-color: #38bdf8; }
        .card-header { padding: 10px 20px; font-size: 12px; background: rgba(0,0,0,0.2); font-weight: bold; }
        .card-body { padding: 20px; }
        .teams { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
        .team-name { font-size: 1.4em; font-weight: bold; width: 40%; }
        .vs { color: #64748b; font-weight: bold; }
        .stats-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin-bottom: 20px; }
        .stat-item { background: #0f172a; padding: 10px; border-radius: 10px; text-align: center; font-size: 13px; }
        .stat-val { display: block; color: #38bdf8; font-weight: bold; font-size: 1.1em; }
        .trend-box { background: rgba(255,255,255,0.05); padding: 12px; border-radius: 10px; font-size: 13px; margin-bottom: 15px; border-right: 4px solid; }
        .prediction-footer { background: #38bdf8; color: #0f172a; padding: 15px; font-weight: bold; text-align: center; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔮 لوحة تحليلات أوراكل الذكية</h1>
            <p>تحليل مباريات اليوم: الجمعة 13 فبراير 2026</p>
        </div>

        <div class="grid">
            {% for m in matches %}
            <div class="match-card">
                <div class="card-header" style="color: {{ m.color }}">{{ m.league }}</div>
                <div class="card-body">
                    <div class="teams">
                        <div class="team-name" style="text-align: right;">{{ m.home }}</div>
                        <div class="vs">VS</div>
                        <div class="team-name" style="text-align: left;">{{ m.away }}</div>
                    </div>

                    <div class="stats-row">
                        <div class="stat-item"><span class="stat-val">{{ m.h2h_wins }}</span><small>H2H</small></div>
                        <div class="stat-item"><span class="stat-val">{{ m.avg_goals }}</span><small>AVG Goals</small></div>
                        <div class="stat-item"><span class="stat-val">{{ m.odds_win }}</span><small>Odds</small></div>
                        <div class="stat-item"><span class="stat-val">{{ m.odds_over }}</span><small>+2.5</small></div>
                    </div>

                    <div class="trend-box" style="border-color: {{ m.color }}">
                        <strong>🔍 التوجهات:</strong> {{ m.trend }}
                    </div>
                </div>
                <div class="prediction-footer" style="background: {{ m.color }}">
                    🎯 التوقع: {{ m.prediction }}
                </div>
            </div>
            {% endfor %}
        </div>
    </div>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE, matches=matches)

if __name__ == '__main__':
    app.run(debug=True)