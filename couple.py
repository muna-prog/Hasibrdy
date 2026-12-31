import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="For Hasi 💖", page_icon="💖", layout="centered")

# Phone ke liye extra space khatam karna
st.markdown("""
<style>
.block-container { padding-top: 0rem !important; padding-bottom: 0rem !important; padding-left: 0rem !important; padding-right: 0rem !important; }
header { visibility: hidden; }
footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

html_code = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<style>
body { margin:0; background:#050514; overflow:hidden; font-family: Arial; }
#wrap { width:100vw; height:100vh; display:flex; flex-direction:column; align-items:center; justify-content:center; background:#050514; }
canvas { width:100vw; max-width:540px; height:auto; }
.btn { background: linear-gradient(45deg, #ff6aa9, #5b8cff); color:white; border:none; padding:12px 22px; border-radius:25px; font-size:16px; font-weight:bold; margin-top:10px; cursor:pointer; box-shadow:0 5px 20px rgba(255,106,169,0.5); }
#letterBox { display:none; color:white; background:#1a1a33; padding:18px; margin:15px; border-radius:15px; text-align:center; font-size:16px; line-height:1.6; border:1px solid #ff6aa9; }
</style>
</head>
<body>
<div id="wrap">
<canvas id="c" width="540" height="820"></canvas>
<button class="btn" onclick="showLetter()">💌 Tap For My Heart</button>
<div id="letterBox"></div>
</div>

<script>
let canvas = document.getElementById("c");
let ctx = canvas.getContext("2d");
let start = Date.now();

let letters = [
  "Happy Birthday Hasi! You are my whole world. ❤️",
  "Your smile is my favourite place in this world. ✨",
  "I prayed for peace, Allah sent you. 🤲",
  "You are 28 now, but you will always be my baby. 🥺",
  "Hasi ❤️ Muna - Forever and always!"
];

function easeOut(x){ return 1 - Math.pow(1-x, 3); }
function blend(a,b,t){
  return `rgb(${Math.floor(a[0]+(b[0]-a[0])*t)},${Math.floor(a[1]+(b[1]-a[1])*t)},${Math.floor(a[2]+(b[2]-a[2])*t)})`;
}
let PINK = [255,106,169];
let BLUE = [91,140,255];

function showLetter(){
  let r = letters[Math.floor(Math.random()*letters.length)];
  let box = document.getElementById("letterBox");
  box.style.display="block";
  box.innerHTML = r;
}

function draw(){
  let now = (Date.now()-start)/1000;
  let p = easeOut(Math.min(now/8, 1));
  let color = blend(PINK, BLUE, p);
  ctx.fillStyle = "#050514";
  ctx.fillRect(0,0,540,820);

  // Moon
  ctx.beginPath(); ctx.fillStyle = color; ctx.arc(450,120,45,0,Math.PI*2); ctx.fill();
  ctx.beginPath(); ctx.fillStyle = "#050514"; ctx.arc(472,110,40,0,Math.PI*2); ctx.fill();

  // Stars - twinkle
  for(let i=0;i<80;i++){
    let x = (i*73)%540;
    let y = (i*37)%400;
    let tw = Math.abs(Math.sin(now*2 + x));
    ctx.fillStyle = `rgba(255,255,255,${0.4+0.6*tw})`;
    ctx.beginPath(); ctx.arc(x,y,1.6,0,Math.PI*2); ctx.fill();
  }

  // Couple
  let boyX=200, girlX=330;
  ctx.strokeStyle=color; ctx.fillStyle=color; ctx.lineWidth=2;
  if(p<1){
    ctx.beginPath(); ctx.arc(boyX,500,35,0,Math.PI*2); ctx.stroke();
    ctx.beginPath(); ctx.arc(girlX,500,35,0,Math.PI*2); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(boyX,535); ctx.lineTo(boyX,650); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(girlX,535); ctx.lineTo(girlX,650); ctx.stroke();
  } else {
    ctx.beginPath(); ctx.arc(boyX,500,35,0,Math.PI*2); ctx.fill();
    ctx.fillStyle="#ffc8dc"; ctx.beginPath(); ctx.arc(girlX,500,35,0,Math.PI*2); ctx.fill();
    ctx.strokeStyle=color; ctx.lineWidth=12;
    ctx.beginPath(); ctx.moveTo(boyX,535); ctx.lineTo(boyX,650); ctx.stroke();
    ctx.strokeStyle="#ffb4d2";
    ctx.beginPath(); ctx.moveTo(girlX,535); ctx.lineTo(girlX,650); ctx.stroke();
    ctx.strokeStyle="white"; ctx.lineWidth=4;
    ctx.beginPath(); ctx.moveTo(boyX+10,580); ctx.lineTo(girlX-10,580); ctx.stroke();
    ctx.font="40px Arial"; ctx.fillText("❤️",250,560);
  }

  // Ground + Progress
  ctx.strokeStyle="#505078"; ctx.lineWidth=2;
  ctx.beginPath(); ctx.moveTo(50,670); ctx.lineTo(490,670); ctx.stroke();
  ctx.fillStyle="#28283c"; ctx.fillRect(50,700,440,10);
  ctx.fillStyle=color; ctx.fillRect(50,700,440*p,10);

  ctx.font="bold 30px Arial"; ctx.fillStyle=color; ctx.textAlign="center";
  ctx.fillText("Hasi ❤️ Muna", 270, 770);

  requestAnimationFrame(draw);
}
draw();
</script>
</body>
</html>
"""

components.html(html_code, height=950)