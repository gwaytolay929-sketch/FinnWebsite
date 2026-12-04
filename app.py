
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html lang="my">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>For Shun Hlae</title>

<style>
* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    min-height: 100vh;
    background: linear-gradient(135deg,#ffe5ef,#ffc4da,#fff0f5);
    font-family: Arial, sans-serif;
    color: #a83d68;
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 20px;
    overflow-x: hidden;
}

.card {
    width: 100%;
    max-width: 450px;
    padding: 35px 25px;
    background: rgba(255,255,255,.78);
    border: 1px solid white;
    border-radius: 28px;
    text-align: center;
    box-shadow: 0 20px 60px #c75b8540;
    backdrop-filter: blur(15px);
    position: relative;
    z-index: 2;
}

.tag {
    font-size: 12px;
    letter-spacing: 4px;
    color: #d47a9d;
    margin-bottom: 25px;
}

.flower {
    font-size: 65px;
    margin-bottom: 15px;
    animation: float 3s ease-in-out infinite;
}

h1 {
    font-size: 32px;
    margin-bottom: 12px;
}

p {
    line-height: 2;
    font-size: 16px;
    margin: 15px 0;
}

button {
    border: none;
    background: linear-gradient(135deg,#ff80a9,#e84f86);
    color: white;
    padding: 15px 28px;
    border-radius: 30px;
    font-size: 15px;
    margin-top: 20px;
    cursor: pointer;
    box-shadow: 0 8px 25px #ed82a9;
    transition: .3s;
}

button:hover {
    transform: translateY(-4px);
}

#letter {
    display: none;
    margin-top: 30px;
    animation: reveal 1s ease;
}

#letter h2 {
    margin-bottom: 15px;
    color: #d7467c;
}

.confession {
    background: #fff0f5;
    border-radius: 20px;
    padding: 20px;
    margin-top: 20px;
    border: 1px solid #ffd1e1;
}

.signature {
    margin-top: 25px;
    font-size: 13px;
    color: #c77b98;
}

.petal {
    position: fixed;
    top: -30px;
    pointer-events: none;
    animation: fall linear forwards;
    z-index: 1;
}

@keyframes float {
    50% { transform: translateY(-12px) rotate(5deg); }
}

@keyframes reveal {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes fall {
    to {
        transform: translateY(110vh) rotate(360deg);
        opacity: 0;
    }
}
</style>
</head>

<body>

<div class="card">

    <div class="tag">A LITTLE SURPRISE FOR YOU</div>

    <div class="flower">🌷</div>

    <h1>For Shun Hlae</h1>

    <p>
        Hello ရွှန်းလဲ့လေး...<br>
        မင်းအတွက် Surprise လေးတစ်ခုရှိတယ်။
    </p>

    <button id="openBtn" onclick="openLetter()">
        Open My Letter ♡
    </button>

    <div id="letter">

        <div style="font-size:45px">💗</div>

        <h2>Dear Shun Hlae</h2>

        <p>
            ရွှန်းလဲ့ရေ...
            <br><br>
            မင်းက ကိုယ့်အတွက် အရမ်းတန်ဖိုးရှိတဲ့သူလေးပါ။
            <br><br>
            မင်းနဲ့ စကားပြောရတဲ့အချိန်တွေကို
            ကိုယ် သဘောကျတယ်။
            <br><br>
            မင်းရဲ့အပြုံးလေးတွေကလည်း
            ကိုယ့်အတွက် အမှတ်တရလေးတွေ ဖြစ်နေတယ်။
        </p>

        
<p style="font-size: 22px; color: #d7467c; font-weight: bold;">
    ကိုယ် မင်းကို ချစ်တယ် Bby ❤️
</p>

        <div class="flower">🌸</div>

        <div class="signature">
            Made with love ♡<br>
            Just for you, Shun Hlae
        </div>

    </div>

</div>

<script>
function openLetter() {
    document.getElementById("letter").style.display = "block";
    document.getElementById("openBtn").style.display = "none";
}

function createPetal() {
    const petal = document.createElement("div");
    petal.className = "petal";
    petal.innerHTML = ["🌸","🌷","💕","♡"][
        Math.floor(Math.random() * 4)
    ];

    petal.style.left = Math.random() * 100 + "vw";
    petal.style.animationDuration = (5 + Math.random() * 5) + "s";
    petal.style.fontSize = (15 + Math.random() * 15) + "px";

    document.body.appendChild(petal);

    setTimeout(() => petal.remove(), 10000);
}

setInterval(createPetal, 600);
</script>

</body>
</html>
"""

if __name__ == "__main__":
    app.run(debug=True)