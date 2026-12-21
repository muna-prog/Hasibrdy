from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>For Hasi 💖</title>
<style>
*{box-sizing:border-box;font-family:'Segoe UI',sans-serif}
body{margin:0;background:#cfe8ff;display:flex;justify-content:center;min-height:100vh}
.phone{width:100%;max-width:420px;background:#eaf6ff;min-height:100vh;padding:20px;text-align:center}
.hidden{display:none!important}
h1{color:#3a6db5} h2{color:#ff6b9d}
input{padding:14px;width:80%;border-radius:20px;border:2px solid #a8c8ff;text-align:center;font-size:18px}
button{padding:13px 28px;border:none;border-radius:30px;background:#4a90e2;color:white;font-size:16px;margin:10px;cursor:pointer}
.pink{background:#ff6b9d}
.card{background:white;border-radius:20px;padding:20px;margin:15px 0}
.gift{font-size:55px;cursor:pointer;margin:8px}
.scratch{background:#ffb6c9;height:110px;border-radius:15px;display:flex;align-items:center;justify-content:center;cursor:pointer;margin:10px 0;font-weight:bold;color:white}
.letter{text-align:left;line-height:1.7;background:#fff8e1;padding:18px;border-radius:15px}
</style>
</head>
<body>
<div class="phone">

<div id="page-lock">
<div style="font-size:70px">🔒💙</div>
<h2>From: Muna<br>For: Hasi</h2>
<p>a little secret...</p>
<p>Enter Password to Open 💌</p>
<input id="pass" placeholder="Enter password...">
<br><br>
<button onclick="checkPass()">UNLOCK 💖</button>
<p id="wrong" style="color:red"></p>
<p style="font-size:12px;color:gray">Hint: 221hasi</p>
</div>

<div id="page-hbd" class="hidden">
<h1>HAPPY BIRTHDAY! 🎉</h1>
<p>Let's get this party started! ✨</p>
<div class="card"><div style="font-size:80px">🐻🎂</div><p>Happy Birthday Hasi!</p></div>
<button onclick="show('page-ready')">NEXT ➜</button>
</div>

<div id="page-ready" class="hidden">
<h1>Are you ready for surprise? 🎁</h1>
<div class="card"><div style="font-size:70px">🐱❤️🐻</div><p id="tease">I Love You 🥺</p></div>
<button class="pink" onclick="show('page-gifts')">YES 💖</button>
<button onclick="noClick()">NO 🙈</button>
</div>

<div id="page-gifts" class="hidden">
<h1>GIFT FOR YOU 🎁</h1>
<p>click any gift to open</p>
<div><span class="gift" onclick="show('page-cake')">🎁</span><span class="gift" onclick="show('page-letter')">🎁</span><span class="gift" onclick="show('page-memory')">🎁</span></div>
<div class="card">🎁 Cake &nbsp; 🎁 Letter &nbsp; 🎁 Memories</div>
</div>

<div id="page-cake" class="hidden">
<h1>Make A Wish! ✨</h1>
<div style="font-size:90px">🎂</div><div style="font-size:40px" id="flame">🕯️</div>
<button onclick="blow()">BLOW CANDLE 💨</button>
<p id="blowMsg"></p>
<button onclick="show('page-gifts')">BACK TO GIFTS</button>
</div>

<div id="page-letter" class="hidden">
<h2>💌 To My Dearest Hasi 💌</h2>
<div class="letter">
You are the home I never knew I needed and the comfort I always look for. I just want you to know that I'm really happy with you, and I will keep choosing you every single day. I love you more than I ever say out loud.<br><br>
Happy Birthday to my favorite human in the whole world! 🥺 May all your sweet dreams and wishes come true.<br><br>
<b>Forever & always yours,<br>Muna 💖</b><br><br>
I promise to be your smile, your strength and your forever. It's your birthday and I'm trying to make your day more special than ever. ✨
</div>
<button onclick="show('page-gifts')">BACK TO GIFTS</button>
</div>

<div id="page-memory" class="hidden">
<h1>Our Sweet Memories 💖</h1>
<div class="scratch" onclick="this.innerHTML='🌇 Dancing in the sunset clouds together ✨';this.style.background='#8ecbff'">✨ SCRATCH ME ✨</div>
<div class="scratch" onclick="this.innerHTML='😂 Your laugh that makes my every day brighter 💛';this.style.background='#8ecbff'">✨ SCRATCH ME ✨</div>
<div class="scratch" onclick="this.innerHTML='🫂 You never left me alone, you are my safest place 🩷';this.style.background='#8ecbff'">✨ SCRATCH ME ✨</div>
<button onclick="show('page-final')">OPEN FINAL SURPRISE 🎁</button>
</div>

<div id="page-final" class="hidden">
<h1>Happy Birthday Hasi! 🎂💖</h1>
<div style="font-size:80px">🎉💐🧸🎀</div>
<p>You are loved more than you know.</p>
<div class="card"><b>From Muna, with all my love 🩷</b><br>221hasi = Forever Us</div>
<button onclick="show('page-gifts')">PLAY AGAIN 🔁</button>
</div>

</div>
<script>
let noCount=0;
function show(id){
 document.querySelectorAll('.phone > div').forEach(d=>d.classList.add('hidden'));
 document.getElementById(id).classList.remove('hidden');
}
function checkPass(){
 let v=document.getElementById('pass').value.trim();
 if(v==='221hasi'){show('page-hbd')}
 else{document.getElementById('wrong').innerText='Wrong password 🥺 Try again! Hint: 221hasi'}
}
function noClick(){
 const msgs=["Don't do this to me 🥺","Look at my cute face 🥺","Are you sure? 🥺","Okay now press YES! 💖"];
 document.getElementById('tease').innerText=msgs[noCount%msgs.length];
 noCount++;
}
function blow(){
 document.getElementById('flame').innerText='💨';
 document.getElementById('blowMsg').innerHTML='Yayyy! Your wish will come true! ✨🎂';
}
</script>
</body>
</html>
    """

if __name__ == '__main__':
    app.run(debug=True)