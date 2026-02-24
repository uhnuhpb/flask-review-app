import random
import uuid
from flask import Flask, render_template_string, request, make_response

app = Flask(__name__)

STORE_NAME = "柳川 美熊野 鉄板ステーキ"
GOOGLE_MAPS_URL = "https://maps.app.goo.gl/Gki6VpZFuq2w4Uw27"

DISCLAIMER_TEXT = (
    "※このページはレビュー投稿を代行・強制するものではありません。"
    "あくまで感想の下書きを補助する目的のものです。"
    "内容はご自身の体験に合わせて自由に修正してください。"
)

# =========================
# 鉄板焼き向け・高品質増量版 SENTENCES
# =========================
SENTENCES = {
    "satisfaction": {
        "5": [
            "全体を通して非常に満足度の高い食事体験でした。",
            "最初から最後まで完成度の高さを感じる内容でした。",
            "期待以上で、印象に残る時間を過ごせました。",
            "細部まで行き届いており、安心して楽しめました。",
            "大人向けの落ち着いた店づくりが印象的でした。",
            "食事・空間・接客のバランスが非常に良かったです。",
            "全体として質の高さを感じる体験でした。",
            "特別な日に利用したくなる完成度でした。",
        ],
        "4": [
            "全体的に満足でき、心地よく過ごせました。",
            "安定感のある食事体験で、好印象でした。",
            "期待通りの内容で、安心感がありました。",
            "無理のないクオリティで、全体としてまとまっていました。",
            "落ち着いて食事を楽しめるお店でした。",
            "全体として好感の持てる内容でした。",
        ],
        "3": [
            "全体として標準的な印象でした。",
            "可もなく不可もなく、無難な内容でした。",
            "大きな不満はなく、普通に利用できました。",
            "特別感は控えめでしたが問題はありませんでした。",
        ],
    },

    "food": {
        "5": [
            "目の前で仕上げられる鉄板焼きは臨場感があり、素材の旨みを存分に楽しめました。",
            "火入れが丁寧で、食感と味のバランスがとても良かったです。",
            "香ばしさが印象的で、満足感のある仕上がりでした。",
            "一皿一皿に技術を感じる内容でした。",
            "素材の良さを引き出す調理が印象的でした。",
            "シンプルながら完成度の高い料理でした。",
            "鉄板焼きならではの良さをしっかり感じられました。",
        ],
        "4": [
            "丁寧に焼き上げられており、最後まで美味しくいただけました。",
            "素材の良さを活かした、安定感のある味でした。",
            "全体的にバランスが良く、安心して楽しめました。",
            "食べ進めやすい仕上がりでした。",
        ],
        "3": [
            "味付けや内容は一般的な印象です。",
            "料理は標準的で、無難に楽しめました。",
            "特に強い印象は残りませんでした。",
        ],
    },

    "service": {
        "5": [
            "スタッフの方の距離感が絶妙で、終始心地よい接客でした。",
            "落ち着いた対応で、安心して食事ができました。",
            "過度にならない気配りが感じられ、好印象でした。",
            "自然体の接客で、居心地の良さを感じました。",
            "タイミングの良い対応が印象的でした。",
        ],
        "4": [
            "丁寧で落ち着いた接客でした。",
            "不快に感じる点はなく、自然な対応でした。",
            "程よい距離感で、安心して利用できました。",
        ],
        "3": [
            "接客は特に可もなく不可もない印象です。",
            "標準的な対応でした。",
            "必要十分な接客でした。",
        ],
    },

    "atmosphere": {
        "5": [
            "店内は落ち着きがあり、特別な時間を演出してくれる雰囲気でした。",
            "大人向けの静かな空間で、ゆっくりと過ごせました。",
            "全体的に洗練されており、居心地の良さを感じました。",
            "鉄板焼きを楽しむのに適した空間でした。",
            "落ち着いた照明と空間づくりが印象的でした。",
        ],
        "4": [
            "静かで、食事に集中できる雰囲気でした。",
            "落ち着いた空間で、違和感なく利用できました。",
            "安心感のある雰囲気でした。",
        ],
        "3": [
            "雰囲気は標準的でした。",
            "特別な印象はありません。",
            "一般的な店内の雰囲気でした。",
        ],
    },

    "revisit": {
        "yes": [
            "また機会があればぜひ再訪したいと思います。",
            "次回も利用したいと感じました。",
            "再訪したいと思えるお店でした。",
        ],
        "maybe": [
            "タイミングが合えば再訪を検討したいです。",
            "機会があれば利用したいと思います。",
        ],
        "no": [
            "今回は一度きりの利用になりそうです。",
        ],
    },
}


def build_draft(selected):
    lines = []

    order = [
        "atmosphere",
        "food",
        "service",
        "satisfaction",
        "revisit",
    ]

    for key in order:
        value = selected.get(key)
        pool = SENTENCES.get(key, {}).get(value)

        if not pool:
            continue

        sentence = random.choice(pool)
        lines.append(sentence)

    return "\n".join(lines)


@app.after_request
def add_no_cache_headers(resp):
    resp.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    resp.headers["Pragma"] = "no-cache"
    resp.headers["Expires"] = "0"
    return resp



FORM_HTML = """
<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ store_name }}</title>
<style>
:root{
  --bg1:#0b1220;
  --bg2:#111827;
  --card:#0f172a;
  --card2:#0b1220;
  --text:#e7e7e7;
  --muted:#a6adbb;
  --line:rgba(255,255,255,.08);
  --gold:#d4af37;
  --red1:#7a1f1f;
  --red2:#b22222;
  --blue:#38bdf8;
}

*{box-sizing:border-box}
body{
  margin:0;
  font-family:-apple-system,BlinkMacSystemFont,"Noto Sans JP",sans-serif;
  color:var(--text);
  background:
    radial-gradient(1200px 700px at 10% 0%, rgba(56,189,248,.16), transparent 55%),
    radial-gradient(900px 600px at 90% 20%, rgba(212,175,55,.12), transparent 55%),
    linear-gradient(180deg, var(--bg1), var(--bg2));
  min-height:100vh;
}

.bg-noise{
  position:fixed; inset:0;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='120' height='120' filter='url(%23n)' opacity='.12'/%3E%3C/svg%3E");
  opacity:.35;
  pointer-events:none;
  mix-blend-mode:overlay;
}

.container{
  max-width:460px;
  margin:0 auto;
  padding:22px 16px 40px;
}

.header{
  padding:18px 8px 14px;
  text-align:center;
}

.badge{
  display:inline-flex;
  align-items:center;
  gap:8px;
  padding:8px 12px;
  border:1px solid var(--line);
  border-radius:999px;
  background:rgba(255,255,255,.04);
  backdrop-filter: blur(8px);
  color:var(--muted);
  font-size:12px;
}

.dot{
  width:8px;height:8px;border-radius:99px;
  background:var(--gold);
  box-shadow:0 0 12px rgba(212,175,55,.55);
}

h1{
  margin:14px 0 8px;
  font-size:22px;
  letter-spacing:.2px;
}

.sub{
  margin:0;
  color:var(--muted);
  font-size:13px;
  line-height:1.6;
}

.card{
  margin-top:18px;
  padding:18px;
  border-radius:20px;
  border:1px solid var(--line);
  background:
    linear-gradient(180deg, rgba(255,255,255,.06), rgba(255,255,255,.02));
  box-shadow:
    0 18px 55px rgba(0,0,0,.35),
    0 1px 0 rgba(255,255,255,.06) inset;
  position:relative;
  overflow:hidden;
}

.card::before{
  content:"";
  position:absolute; inset:-40%;
  background: radial-gradient(circle at 20% 30%, rgba(56,189,248,.10), transparent 45%),
              radial-gradient(circle at 80% 40%, rgba(212,175,55,.10), transparent 45%);
  transform: rotate(10deg);
  filter: blur(2px);
  pointer-events:none;
}

.disclaimer{
  position:relative;
  font-size:11px;
  color:rgba(231,231,231,.72);
  line-height:1.7;
  padding:12px 12px;
  border:1px dashed rgba(255,255,255,.14);
  border-radius:14px;
  background:rgba(0,0,0,.12);
}

.section{
  position:relative;
  margin-top:16px;
  padding-top:16px;
  border-top:1px solid rgba(255,255,255,.08);
}

.label{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:10px;
  font-size:14px;
  margin-bottom:10px;
}

.pill{
  font-size:11px;
  color:rgba(231,231,231,.75);
  border:1px solid rgba(255,255,255,.10);
  border-radius:999px;
  padding:5px 9px;
  background:rgba(255,255,255,.04);
}

.stars-row{
  display:flex;
  gap:10px;
}

.star-btn{
  flex:1;
  border:1px solid rgba(255,255,255,.10);
  background:rgba(255,255,255,.04);
  border-radius:16px;
  padding:14px 10px;
  cursor:pointer;
  transition: transform .15s ease, box-shadow .15s ease, border-color .15s ease;
  position:relative;
  overflow:hidden;
}

.star-btn:hover{
  transform: translateY(-1px);
  border-color: rgba(56,189,248,.35);
  box-shadow: 0 10px 25px rgba(0,0,0,.25);
}

.star-btn:active{
  transform: translateY(0px) scale(.99);
}

.star-wrap{
  display:flex;
  justify-content:center;
  gap:4px;
  filter: drop-shadow(0 10px 18px rgba(0,0,0,.35));
}

.star{
  width:18px; height:18px;
  opacity:.38;
  transform: translateZ(0);
}

.star-btn.active{
  border-color: rgba(212,175,55,.55);
  box-shadow:
    0 14px 30px rgba(0,0,0,.35),
    0 0 26px rgba(212,175,55,.16);
}

.star-btn.active .star{
  opacity:1;
  animation: pulse 1.8s ease-in-out infinite;
  filter: drop-shadow(0 0 10px rgba(212,175,55,.55));
}

@keyframes pulse{
  0%,100%{ transform: scale(1); }
  50%{ transform: scale(1.06); }
}

.smallhint{
  margin-top:10px;
  font-size:12px;
  color:rgba(231,231,231,.72);
  min-height:18px;
}

select{
  width:100%;
  margin-top:10px;
  padding:14px 12px;
  border-radius:14px;
  border:1px solid rgba(255,255,255,.12);
  background:rgba(15,23,42,.55);
  color:var(--text);
  font-size:15px;
  outline:none;
}

.cta{
  margin-top:16px;
  width:100%;
  padding:16px 14px;
  border:0;
  border-radius:16px;
  cursor:pointer;
  color:#fff;
  font-size:16px;
  letter-spacing:.2px;
  background:
    linear-gradient(135deg, rgba(122,31,31,1), rgba(178,34,34,1));
  box-shadow:
    0 18px 35px rgba(178,34,34,.25),
    0 1px 0 rgba(255,255,255,.10) inset;
  transition: transform .15s ease, box-shadow .15s ease, filter .15s ease;
  position:relative;
  overflow:hidden;
}

.cta::after{
  content:"";
  position:absolute; top:-60%; left:-40%;
  width:60%; height:220%;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,.22), transparent);
  transform: rotate(18deg);
  animation: shine 3.2s ease-in-out infinite;
}

@keyframes shine{
  0%{ left:-60%; opacity:0; }
  15%{ opacity:1; }
  35%{ left:120%; opacity:0; }
  100%{ left:120%; opacity:0; }
}

.cta:hover{
  transform: translateY(-1px);
  filter: brightness(1.02);
  box-shadow:
    0 22px 45px rgba(178,34,34,.30),
    0 1px 0 rgba(255,255,255,.10) inset;
}

.footer-id{
  margin-top:12px;
  text-align:center;
  color:rgba(231,231,231,.45);
  font-size:11px;
}

.loading{
  position:fixed; inset:0;
  display:none;
  align-items:center;
  justify-content:center;
  background: rgba(0,0,0,.45);
  backdrop-filter: blur(10px);
  z-index:9999;
}

.loading.on{ display:flex; }

.loading-card{
  width:min(420px, 92vw);
  border-radius:22px;
  border:1px solid rgba(255,255,255,.12);
  background:
    radial-gradient(1200px 600px at 10% 0%, rgba(56,189,248,.12), transparent 50%),
    radial-gradient(900px 600px at 90% 30%, rgba(212,175,55,.10), transparent 55%),
    linear-gradient(180deg, rgba(255,255,255,.06), rgba(255,255,255,.03));
  box-shadow: 0 24px 70px rgba(0,0,0,.45);
  padding:22px;
  text-align:center;
}

.loading-title{
  font-size:16px;
  margin:2px 0 12px;
}

.spinner{
  width:56px; height:56px;
  margin:0 auto 12px;
  border-radius:999px;
  border:3px solid rgba(255,255,255,.12);
  border-top-color: rgba(212,175,55,.85);
  animation: spin 1s linear infinite;
  box-shadow: 0 0 18px rgba(212,175,55,.18);
}

@keyframes spin{ to{ transform: rotate(360deg); } }

.loading-steps{
  font-size:12px;
  color:rgba(231,231,231,.75);
  line-height:1.7;
  min-height:42px;
}

@media (prefers-reduced-motion: reduce){
  .cta::after, .spinner, .star-btn.active .star{ animation:none !important; }
}
</style>
<script>


function starSVG(){
  return `
  <svg class="star" viewBox="0 0 24 24" aria-hidden="true">
    <path fill="rgb(212,175,55)" d="M12 2.6l2.94 6.15 6.78.98-4.91 4.79 1.16 6.77L12 18.9 5.03 22.3l1.16-6.77L1.28 9.73l6.78-.98L12 2.6z"/>
  </svg>`;
}

function setRating(group, value){
  document.getElementById(group).value = value;
  const buttons = document.querySelectorAll(`[data-group="${group}"]`);
  buttons.forEach(btn => {
    btn.classList.toggle("active", btn.dataset.value === value);
  });

  const hint = document.getElementById(group + "_hint");
  const map = { "5":"最高", "4":"良い", "3":"ふつう" };
  hint.textContent = `選択: ${map[value]} (${value})`;
}

function initStars(){
  document.querySelectorAll(".star-btn").forEach(btn=>{
    const v = parseInt(btn.dataset.value, 10);
    const wrap = btn.querySelector(".star-wrap");
    wrap.innerHTML = "";
    for(let i=0;i<v;i++) wrap.insertAdjacentHTML("beforeend", starSVG());
  });

  // defaults
  ["satisfaction","food","service","atmosphere"].forEach(g=>{
    setRating(g, "5");
  });
}

function showLoading(){
  const overlay = document.getElementById("loading");
  overlay.classList.add("on");

  const steps = document.getElementById("loadingSteps");
  let idx = 0;
  steps.textContent = HINTS[idx];

  const t = setInterval(()=>{
    idx = (idx + 1) % HINTS.length;
    steps.textContent = HINTS[idx];
  }, 520);

  // keep interval id so it doesn't leak if navigation blocks
  overlay.dataset.timer = String(t);
}

window.addEventListener("DOMContentLoaded", initStars);
</script>
</head>
<body>
<div class="bg-noise"></div>

<div class="loading" id="loading" role="dialog" aria-modal="true">
  <div class="loading-card">
    <div class="spinner"></div>
    <div class="loading-title">レビュー下書きを作成しています</div>
    <div class="loading-steps" id="loadingSteps"></div>
    <div class="footer-id">Request ID: {{ session_id }}</div>
  </div>
</div>

<div class="container">
  <div class="header">
    <div class="badge"><span class="dot"></span> feedback helper</div>
    <h1>{{ store_name }}</h1>
    <p class="sub">選択した内容に合わせて下書きを作成します。内容は自由に調整してください。</p>
  </div>

  <div class="card">
    <div class="disclaimer">{{ disclaimer }}</div>

    <form method="post" action="/thankyou/{{ session_id }}" onsubmit="showLoading()">
      {% for key, label in [
        ("satisfaction","満足度"),
        ("food","料理"),
        ("service","接客"),
        ("atmosphere","雰囲気")
      ] %}
      <div class="section">
        <div class="label">
          <span>{{ label }}</span>
          <span class="pill">tap to rate</span>
        </div>

        <div class="stars-row">
          {% for v in ["3","4","5"] %}
          <button type="button"
                  class="star-btn {{ key }}"
                  data-group="{{ key }}"
                  data-value="{{ v }}"
                  onclick="setRating('{{ key }}','{{ v }}')"
                  aria-label="{{ label }} {{ v }}">
            <div class="star-wrap"></div>
          </button>
          {% endfor %}
        </div>

        <div class="smallhint" id="{{ key }}_hint"></div>
        <input type="hidden" name="{{ key }}" id="{{ key }}" value="5">
      </div>
      {% endfor %}

      <div class="section">
        <div class="label">
          <span>また来たいと思いましたか</span>
          <span class="pill">optional</span>
        </div>
        <select name="revisit">
          <option value="yes">はい</option>
          <option value="maybe">機会があれば</option>
          <option value="no">今回は一度</option>
        </select>
      </div>

      <button class="cta" type="submit">下書きを作成</button>
      <div class="footer-id">Session ID: {{ session_id }}</div>
    </form>
  </div>
</div>
</body>
</html>
"""

THANKYOU_HTML = """
<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ありがとうございました</title>
<style>
:root{
  --bg1:#0b1220; --bg2:#111827;
  --text:#e7e7e7; --muted:#a6adbb;
  --line:rgba(255,255,255,.10);
  --gold:#d4af37;
}
*{box-sizing:border-box}
body{
  margin:0;
  font-family:-apple-system,BlinkMacSystemFont,"Noto Sans JP",sans-serif;
  color:var(--text);
  background:
    radial-gradient(1200px 700px at 10% 0%, rgba(56,189,248,.14), transparent 55%),
    radial-gradient(900px 600px at 90% 20%, rgba(212,175,55,.12), transparent 55%),
    linear-gradient(180deg, var(--bg1), var(--bg2));
  min-height:100vh;
  display:flex;
  align-items:center;
  justify-content:center;
  padding:20px;
}
.card{
  width:min(460px, 92vw);
  border-radius:22px;
  border:1px solid var(--line);
  background: linear-gradient(180deg, rgba(255,255,255,.06), rgba(255,255,255,.03));
  box-shadow: 0 24px 70px rgba(0,0,0,.45);
  padding:22px;
  text-align:center;
}
.badge{
  display:inline-flex; align-items:center; gap:8px;
  padding:8px 12px;
  border:1px solid rgba(255,255,255,.10);
  border-radius:999px;
  background:rgba(255,255,255,.04);
  color:var(--muted);
  font-size:12px;
}
.dot{
  width:8px;height:8px;border-radius:99px;
  background:var(--gold);
  box-shadow:0 0 14px rgba(212,175,55,.55);
}
h1{
  margin:14px 0 8px;
  font-size:20px;
  letter-spacing:.2px;
}
p{
  margin:0 0 14px;
  color:rgba(231,231,231,.80);
  font-size:13px;
  line-height:1.7;
}
.btn{
  width:100%;
  padding:14px 12px;
  border:0;
  border-radius:16px;
  cursor:pointer;
  color:#0b1220;
  font-size:16px;
  background: linear-gradient(135deg, rgba(212,175,55,1), rgba(255,235,160,1));
  box-shadow: 0 18px 35px rgba(212,175,55,.18);
}
.id{
  margin-top:12px;
  font-size:11px;
  color:rgba(231,231,231,.45);
}
</style>
</head>
<body>
  <div class="card">
    <div class="badge"><span class="dot"></span> thank you</div>
    <h1>ご協力ありがとうございました</h1>
    <p>下書きをご用意しました。内容はご自身の体験に合わせて自由に調整してください。</p>

    <form method="post" action="/result/{{ session_id }}">
      {% for k,v in form_data.items() %}
        <input type="hidden" name="{{ k }}" value="{{ v }}">
      {% endfor %}
      <button class="btn" type="submit">下書きを表示する</button>
    </form>

    <div class="id">Request ID: {{ session_id }}</div>
  </div>
</body>
</html>
"""

RESULT_HTML = """
<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>レビュー下書き</title>
<style>
:root{
  --bg1:#0b1220; --bg2:#111827;
  --text:#e7e7e7; --muted:#a6adbb;
  --line:rgba(255,255,255,.10);
  --gold:#d4af37;
  --paper:#f6f2e8;
  --paperText:#1b1f2a;
  --blue:#38bdf8;
}
*{box-sizing:border-box}
body{
  margin:0;
  font-family:-apple-system,BlinkMacSystemFont,"Noto Sans JP",sans-serif;
  color:var(--text);
  background:
    radial-gradient(1200px 700px at 10% 0%, rgba(56,189,248,.14), transparent 55%),
    radial-gradient(900px 600px at 90% 20%, rgba(212,175,55,.12), transparent 55%),
    linear-gradient(180deg, var(--bg1), var(--bg2));
  min-height:100vh;
}
.container{
  max-width:460px;
  margin:0 auto;
  padding:22px 16px 40px;
}
.top{
  text-align:center;
  padding:10px 8px 14px;
}
.badge{
  display:inline-flex; align-items:center; gap:8px;
  padding:8px 12px;
  border:1px solid rgba(255,255,255,.10);
  border-radius:999px;
  background:rgba(255,255,255,.04);
  color:var(--muted);
  font-size:12px;
}
.dot{
  width:8px;height:8px;border-radius:99px;
  background:var(--gold);
  box-shadow:0 0 14px rgba(212,175,55,.55);
}
h1{
  margin:12px 0 6px;
  font-size:20px;
}
.sub{
  margin:0;
  color:rgba(231,231,231,.75);
  font-size:13px;
  line-height:1.7;
}
.card{
  margin-top:16px;
  border-radius:22px;
  border:1px solid var(--line);
  background: linear-gradient(180deg, rgba(255,255,255,.06), rgba(255,255,255,.03));
  box-shadow: 0 24px 70px rgba(0,0,0,.45);
  padding:16px;
}
.paper{
  border-radius:18px;
  background:var(--paper);
  color:var(--paperText);
  padding:14px;
  box-shadow: 0 10px 25px rgba(0,0,0,.12);
}
textarea{
  width:100%;
  border:0;
  resize:vertical;
  min-height:180px;
  border-radius:14px;
  padding:14px;
  outline:none;
  font-size:14px;
  line-height:1.75;
  background:rgba(255,255,255,.65);
}
.actions{
  margin-top:12px;
  display:flex;
  gap:10px;
}
.btn{
  flex:1;
  border:0;
  border-radius:16px;
  padding:14px 12px;
  cursor:pointer;
  font-size:15px;
  box-shadow: 0 18px 35px rgba(0,0,0,.25);
}
.copy{
  background: linear-gradient(135deg, rgba(212,175,55,1), rgba(255,235,160,1));
  color:#0b1220;
}
.maps{
  background: rgba(15,23,42,.55);
  color:var(--text);
  border:1px solid rgba(255,255,255,.12);
}
.msg{
  margin-top:10px;
  font-size:12px;
  color:rgba(231,231,231,.75);
  min-height:18px;
  text-align:center;
}
.small{
  margin-top:12px;
  font-size:11px;
  color:rgba(231,231,231,.55);
  line-height:1.7;
}
.id{
  margin-top:10px;
  font-size:11px;
  color:rgba(231,231,231,.45);
  text-align:center;
}
</style>
<script>
async function copyText(){
  const ta = document.getElementById("draft");
  try{
    await navigator.clipboard.writeText(ta.value);
    document.getElementById("msg").textContent = "コピーしました";
  }catch(e){
    ta.select();
    document.getElementById("msg").textContent = "コピーできない場合は選択してコピーしてください";
  }
}
</script>
</head>
<body>
  <div class="container">
    <div class="top">
      <div class="badge"><span class="dot"></span> review draft</div>
      <h1>レビュー下書き</h1>
      <p class="sub">内容は自由に編集できます。必要に応じて短くしても大丈夫です。</p>
    </div>

    <div class="card">
      <div class="paper">
        <textarea id="draft">{{ draft }}</textarea>
      </div>

      <div class="actions">
        <button class="btn copy" onclick="copyText()">コピー</button>
        <a class="btn maps" href="{{ google_maps_url }}" target="_blank" style="text-decoration:none;display:flex;align-items:center;justify-content:center;">
          Googleマップで投稿する
        </a>
      </div>

      <div class="msg" id="msg"></div>
      <div class="small">{{ disclaimer }}</div>
      <div class="id">Random ID: {{ session_id }}</div>
    </div>
  </div>
</body>
</html>
"""


@app.route("/", methods=["GET"])
def index():
    session_id = uuid.uuid4().hex
    resp = make_response(
        render_template_string(
            FORM_HTML,
            store_name=STORE_NAME,
            disclaimer=DISCLAIMER_TEXT,
            session_id=session_id,
        )
    )
    return resp


@app.route("/thankyou/<session_id>", methods=["POST"])
def thankyou(session_id):
    resp = make_response(
        render_template_string(
            THANKYOU_HTML,
            session_id=session_id,
            form_data=request.form,
        )
    )
    return resp


@app.route("/result/<session_id>", methods=["POST"])
def result(session_id):
    selected = {
        k: request.form.get(k)
        for k in ["satisfaction", "food", "service", "atmosphere", "revisit"]
    }
    draft = build_draft(selected)

    resp = make_response(
        render_template_string(
            RESULT_HTML,
            draft=draft,
            google_maps_url=GOOGLE_MAPS_URL,
            disclaimer=DISCLAIMER_TEXT,
            session_id=session_id,
        )
    )
    return resp

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)