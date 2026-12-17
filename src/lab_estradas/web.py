"""Trilingual page for ARA 1074 (EN default, PT, ES) — slider hero."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1074 — Road Lab</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -12%,#0f766e66,transparent),radial-gradient(820px 520px at 112% 112%,#155e7566,transparent),#04141a;color:#ecfeff}
.wrap{max-width:1200px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.15);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#99f6e4;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#2dd4bf,#22d3ee);color:#042f2e}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px}.sub{color:#a5d8d2;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:1.15fr 1fr;gap:18px;margin-top:22px}@media(max-width:900px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.13);border-radius:26px;padding:22px;backdrop-filter:blur(14px);min-width:0}
.slider{margin:20px 0}.slider .row{display:flex;flex-wrap:wrap;gap:8px;justify-content:space-between;align-items:baseline}
.slider label{font-weight:700;color:#ccfbf1}.slider output{font-size:clamp(24px,3.4vw,36px);font-weight:800;color:#2dd4bf}
.slider small{color:#8fc7bf}
input[type=range]{width:100%;appearance:none;height:12px;border-radius:999px;background:linear-gradient(90deg,#2dd4bf var(--fill,50%),rgba(255,255,255,.14) var(--fill,50%));outline:none;margin:12px 0 4px}
input[type=range]::-webkit-slider-thumb{appearance:none;width:30px;height:30px;border-radius:50%;background:#ecfeff;border:5px solid #2dd4bf;box-shadow:0 0 18px #2dd4bf88;cursor:pointer}
input[type=range]::-moz-range-thumb{width:22px;height:22px;border-radius:50%;background:#ecfeff;border:5px solid #2dd4bf;cursor:pointer}
.minis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:6px 20px;border-top:1px dashed rgba(255,255,255,.18);margin-top:8px;padding-top:8px}
.minis .slider output{font-size:20px}.minis input[type=range]{height:8px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:16px;min-width:0}
.kpi b{font-size:clamp(24px,3vw,32px);display:block;color:#fff;overflow-wrap:anywhere}.kpi span{color:#8fc7bf;font-size:12px;text-transform:uppercase;letter-spacing:.07em}
table{width:100%;border-collapse:collapse;font-size:14px}th,td{padding:9px 8px;text-align:right;border-bottom:1px solid rgba(255,255,255,.1);overflow-wrap:anywhere}
th:first-child,td:first-child{text-align:left}th{color:#8fc7bf;font-size:12px;text-transform:uppercase}
.dot{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:7px}
textarea{width:100%;min-height:110px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#031017;color:#ecfeff;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#2dd4bf,#22d3ee);color:#042f2e;cursor:pointer;margin-top:12px}
.note{color:#8fc7bf;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1074</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="sliders"></h2>
<div class="slider"><div class="row"><label data-i18n="traffic"></label><output id="o-traffic"></output></div>
<input type="range" id="s-traffic" min="500" max="60000" step="500" value="12000"><small data-i18n="perDay"></small></div>
<div class="slider"><div class="row"><label data-i18n="maintenance"></label><output id="o-maintenance"></output></div>
<input type="range" id="s-maintenance" min="0" max="150000" step="2500" value="45000"><small data-i18n="perKmYear"></small></div>
<div class="slider"><div class="row"><label data-i18n="speed"></label><output id="o-speed"></output></div>
<input type="range" id="s-speed" min="40" max="130" step="5" value="90"><small>km/h</small></div>
<div class="minis">
<div class="slider"><div class="row"><label data-i18n="length"></label><output id="o-length"></output></div>
<input type="range" id="s-length" min="10" max="400" step="10" value="120"><small>km</small></div>
<div class="slider"><div class="row"><label data-i18n="initial"></label><output id="o-initial"></output></div>
<input type="range" id="s-initial" min="30" max="100" step="1" value="78"><small data-i18n="points"></small></div>
<div class="slider"><div class="row"><label data-i18n="years"></label><output id="o-years"></output></div>
<input type="range" id="s-years" min="5" max="30" step="1" value="15"><small data-i18n="yearsUnit"></small></div>
</div>
<p class="note" data-i18n="sliderHint"></p></section>
<section class="card"><h2 data-i18n="results"></h2><div class="kpis">
<div class="kpi"><span data-i18n="finalCondition"></span><b id="k-cond">–</b></div>
<div class="kpi"><span data-i18n="totalCost"></span><b id="k-cost">–</b></div>
<div class="kpi"><span data-i18n="travelTime"></span><b id="k-travel">–</b></div>
<div class="kpi"><span data-i18n="rehabs"></span><b id="k-rehab">–</b></div>
<div class="kpi"><span data-i18n="minCondition"></span><b id="k-min">–</b></div>
<div class="kpi"><span data-i18n="grade"></span><b id="k-grade">–</b></div></div>
<h2 data-i18n="curves"></h2><svg id="chart" viewBox="0 0 640 300" style="width:100%;height:auto" role="img"></svg>
<p class="note" data-i18n="threshold"></p></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="compare"></h2>
<div style="overflow-x:auto"><table><thead><tr><th data-i18n="scenario"></th><th data-i18n="finalCondition"></th>
<th data-i18n="totalCost"></th><th data-i18n="travelTime"></th><th data-i18n="rehabs"></th><th data-i18n="grade"></th></tr></thead>
<tbody id="tbody"></tbody></table></div></section>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="simulate"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Road Lab",subtitle:"Drag the sliders and watch pavement condition, accumulated cost and travel time evolve year by year — scenarios compared live, private and offline.",sliders:"Scenario sliders",traffic:"Traffic flow",maintenance:"Maintenance investment",speed:"Speed limit",length:"Road length",initial:"Initial condition",years:"Horizon",perDay:"vehicles per day",perKmYear:"dollars per km per year",points:"condition points (0–100)",yearsUnit:"years",sliderHint:"Every move re-simulates locally: wear from traffic and speed, restoration from maintenance, rehabilitation when condition collapses.",results:"Projected outcome",finalCondition:"Final condition",totalCost:"Total cost",travelTime:"Travel time",rehabs:"Rehabilitations",minCondition:"Worst condition",grade:"Grade",curves:"Condition curves",threshold:"Dashed line: rehabilitation threshold (35). Rings mark rehabilitation years.",compare:"Scenario comparison",scenario:"Scenario",base:"Base",more_maintenance:"More maintenance (+80%)",low_maintenance:"Low maintenance (−65%)",high_traffic:"High traffic (+70%)",try:"Simulate your scenario",tryhint:"Paste JSON with the scenario fields and simulate locally.",simulate:"Simulate",ok:"Simulation updated.",err:"Invalid JSON or scenario values.",limits:"Honest limits: a simplified educational model with invented coefficients. It is not road engineering design and does not replace pavement surveys, traffic counts or official highway agencies."},
pt:{title:"Laboratório de Estradas",subtitle:"Arraste os sliders e veja a condição do pavimento, o custo acumulado e o tempo de viagem evoluírem ano a ano — cenários comparados ao vivo, privado e offline.",sliders:"Sliders do cenário",traffic:"Fluxo de tráfego",maintenance:"Investimento em manutenção",speed:"Velocidade limite",length:"Extensão da estrada",initial:"Condição inicial",years:"Horizonte",perDay:"veículos por dia",perKmYear:"dólares por km por ano",points:"pontos de condição (0–100)",yearsUnit:"anos",sliderHint:"Cada movimento ressimula localmente: desgaste do tráfego e da velocidade, restauração da manutenção, recapeamento quando a condição desaba.",results:"Resultado projetado",finalCondition:"Condição final",totalCost:"Custo total",travelTime:"Tempo de viagem",rehabs:"Recapeamentos",minCondition:"Pior condição",grade:"Nota",curves:"Curvas de condição",threshold:"Linha tracejada: limiar de recapeamento (35). Anéis marcam os anos de recapeamento.",compare:"Comparação de cenários",scenario:"Cenário",base:"Base",more_maintenance:"Mais manutenção (+80%)",low_maintenance:"Pouca manutenção (−65%)",high_traffic:"Tráfego alto (+70%)",try:"Simule seu cenário",tryhint:"Cole JSON com os campos do cenário e simule localmente.",simulate:"Simular",ok:"Simulação atualizada.",err:"JSON ou valores do cenário inválidos.",limits:"Limites honestos: modelo educacional simplificado, com coeficientes inventados. Não é projeto de engenharia rodoviária e não substitui levantamento de pavimento, contagem de tráfego nem órgãos rodoviários oficiais."},
es:{title:"Laboratorio de Carreteras",subtitle:"Arrastra los controles y observa cómo evolucionan año a año el estado del pavimento, el costo acumulado y el tiempo de viaje — escenarios comparados en vivo, privado y sin conexión.",sliders:"Controles del escenario",traffic:"Flujo de tráfico",maintenance:"Inversión en mantenimiento",speed:"Velocidad límite",length:"Longitud de la carretera",initial:"Estado inicial",years:"Horizonte",perDay:"vehículos por día",perKmYear:"dólares por km por año",points:"puntos de estado (0–100)",yearsUnit:"años",sliderHint:"Cada movimiento vuelve a simular localmente: desgaste del tráfico y la velocidad, restauración del mantenimiento, rehabilitación cuando el estado se desploma.",results:"Resultado proyectado",finalCondition:"Estado final",totalCost:"Costo total",travelTime:"Tiempo de viaje",rehabs:"Rehabilitaciones",minCondition:"Peor estado",grade:"Nota",curves:"Curvas de estado",threshold:"Línea discontinua: umbral de rehabilitación (35). Los anillos marcan los años de rehabilitación.",compare:"Comparación de escenarios",scenario:"Escenario",base:"Base",more_maintenance:"Más mantenimiento (+80%)",low_maintenance:"Poco mantenimiento (−65%)",high_traffic:"Tráfico alto (+70%)",try:"Simula tu escenario",tryhint:"Pega JSON con los campos del escenario y simula localmente.",simulate:"Simular",ok:"Simulación actualizada.",err:"JSON o valores del escenario no válidos.",limits:"Límites honestos: modelo educativo simplificado, con coeficientes inventados. No es diseño de ingeniería vial y no sustituye estudios de pavimento, conteos de tráfico ni organismos viales oficiales."}};
let lang=localStorage.getItem("ara1074-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,timer=null;
const COLORS=["#2dd4bf","#a3e635","#fb7185","#facc15"];
const LOCALE={en:"en-US",pt:"pt-BR",es:"es-ES"};
const money=v=>"$"+(v/1e6).toLocaleString(LOCALE[lang],{maximumFractionDigits:1})+"M";
const num=v=>Number(v).toLocaleString(LOCALE[lang]);
function params(){return{traffic_vehicles_day:+document.getElementById("s-traffic").value,
 maintenance_per_km_year:+document.getElementById("s-maintenance").value,
 speed_limit_kmh:+document.getElementById("s-speed").value,
 length_km:+document.getElementById("s-length").value,
 initial_condition:+document.getElementById("s-initial").value,
 years:+document.getElementById("s-years").value};}
function outputs(){const p=params();
 document.getElementById("o-traffic").textContent=num(p.traffic_vehicles_day);
 document.getElementById("o-maintenance").textContent="$"+num(p.maintenance_per_km_year);
 document.getElementById("o-speed").textContent=p.speed_limit_kmh;
 document.getElementById("o-length").textContent=p.length_km;
 document.getElementById("o-initial").textContent=p.initial_condition;
 document.getElementById("o-years").textContent=p.years;
 document.querySelectorAll("input[type=range]").forEach(s=>{
  s.style.setProperty("--fill",((s.value-s.min)/(s.max-s.min)*100)+"%");});}
function chart(){const years=data.params.years;
 const X=y=>46+y/years*566, Y=c=>262-c/100*228;
 let svg="";
 [0,25,50,75,100].forEach(c=>{svg+='<line x1="46" y1="'+Y(c)+'" x2="612" y2="'+Y(c)+'" stroke="#ffffff" stroke-opacity=".12"/>'
  +'<text x="8" y="'+(Y(c)+5)+'" fill="#99f6e4" font-size="13">'+c+"</text>";});
 svg+='<line x1="46" y1="'+Y(35)+'" x2="612" y2="'+Y(35)+'" stroke="#fb7185" stroke-dasharray="7 6"/>';
 data.comparison.forEach((c,ci)=>{const pts=c.series.map(r=>X(r.year).toFixed(1)+","+Y(r.condition).toFixed(1)).join(" ");
  svg+='<polyline points="'+pts+'" fill="none" stroke="'+COLORS[ci]+'" stroke-width="3.5" stroke-linejoin="round"/>';
  c.series.filter(r=>r.rehab).forEach(r=>{svg+='<circle cx="'+X(r.year)+'" cy="'+Y(r.condition)+'" r="7" fill="none" stroke="'+COLORS[ci]+'" stroke-width="3"/>';});});
 document.getElementById("chart").innerHTML=svg;}
function render(){if(!data)return;const s=data.summary,t=I18N[lang];
 document.getElementById("k-cond").textContent=s.final_condition;
 document.getElementById("k-cost").textContent=money(s.total_cost);
 document.getElementById("k-travel").textContent=s.final_travel_minutes+" min";
 document.getElementById("k-rehab").textContent=s.rehabs;
 document.getElementById("k-min").textContent=s.min_condition;
 document.getElementById("k-grade").textContent=s.grade;
 document.getElementById("tbody").innerHTML=data.comparison.map((c,ci)=>
  "<tr><td><span class='dot' style='background:"+COLORS[ci]+"'></span>"+t[c.name]+"</td><td>"
  +c.final_condition+"</td><td>"+money(c.total_cost)+"</td><td>"+c.final_travel_minutes+" min</td><td>"
  +c.rehabs+"</td><td>"+c.grade+"</td></tr>").join("");
 chart();}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 outputs();render();}
async function simulate(body){const r=await fetch("/api/simulate",{method:"POST",
 headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});
 if(!r.ok)throw 0; data=await r.json(); render();}
document.querySelectorAll("input[type=range]").forEach(s=>s.oninput=()=>{outputs();
 clearTimeout(timer);timer=setTimeout(()=>simulate(params()).catch(()=>{}),120);});
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;
 localStorage.setItem("ara1074-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{
 await simulate(JSON.parse(document.getElementById("input").value));
 document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
document.getElementById("input").value=JSON.stringify({length_km:120,traffic_vehicles_day:12000,
 maintenance_per_km_year:45000,speed_limit_kmh:90,initial_condition:78,years:15},null,2);
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
apply();
</script></body></html>
"""
