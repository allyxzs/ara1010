"""Trilingual page (EN default / PT / ES), dark bridge-of-ship dashboard."""

PAGINA_HTML = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 1010 — Ocean Monitor</title>
<style>
:root{--bg:#040b16;--panel:rgba(255,255,255,.05);--line:rgba(34,211,238,.25);--txt:#e0f2fe;--mut:#8fb3cc;--acc:#22d3ee;--acc2:#38bdf8}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(950px 540px at 88% -10%,rgba(34,211,238,.18),transparent),radial-gradient(760px 520px at -12% 112%,rgba(29,78,216,.28),transparent),var(--bg);color:var(--txt);padding:22px}
.wrap{max-width:1120px;margin:auto}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
h1{margin:0;font-size:clamp(26px,4vw,40px)}h1 span{color:var(--acc)}.sub{color:var(--mut);margin:4px 0 0}
.langs{display:flex;gap:6px}.langs button{background:var(--panel);color:var(--mut);border:1px solid var(--line);border-radius:999px;padding:7px 16px;cursor:pointer;font-weight:700}
.langs button.on{background:var(--acc);color:#02141c;border-color:var(--acc)}
.buoys{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px;margin-top:20px}
.buoy{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:18px;backdrop-filter:blur(10px);cursor:pointer}
.buoy.sel{outline:2px solid var(--acc)}
.ring{width:64px;height:64px;border-radius:50%;border:3px solid var(--acc2);display:grid;place-items:center;font-size:26px;color:var(--acc);margin-bottom:10px}
.name{font-weight:800;font-size:18px}.coords{color:var(--mut);font-size:13px}
.big{font-size:36px;font-weight:900;margin:8px 0 0}.unit{color:var(--mut);font-size:14px}
.rows{margin-top:10px;color:var(--mut);font-size:14px;line-height:1.7}.rows b{color:var(--txt)}
.dot{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:7px}
.ok{background:#2dd4bf}.warn{background:#fbbf24}.alert{background:#fb7185}
.card{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:18px;margin-top:18px;backdrop-filter:blur(10px)}
ul{margin:8px 0;padding-left:20px;line-height:1.6}
.wave{width:100%;height:70px;display:block;margin-top:6px}
.note{color:var(--mut);font-size:13px;margin-top:16px;line-height:1.5}
</style></head><body><div class="wrap">
<header><div><h1>ARA 1010 · <span data-i18n="title"></span></h1><p class="sub" data-i18n="subtitle"></p></div>
<nav class="langs"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>

<div class="buoys" id="buoys"></div>

<section class="card"><h2><span data-i18n="alertsFor"></span>: <span id="selName"></span></h2>
<ul id="alertList"></ul>
<svg class="wave" viewBox="0 0 880 70" preserveAspectRatio="none" aria-hidden="true">
<path id="wavePath" fill="none" stroke="#22d3ee" stroke-width="3"/>
<path id="wavePath2" fill="none" stroke="#1d4ed8" stroke-width="3" opacity="0.7"/></svg>
<p class="note" data-i18n="summary" id="summary"></p></section>
<p class="note" data-i18n="limits"></p>
</div>
<script>
const I18N = {
"en":{"title":"Ocean Monitor","subtitle":"Buoy panel: temperature, pH, waves and tide with auditable alert thresholds — local and private.","alertsFor":"Alerts","noAlerts":"No alerts — all indicators within thresholds.","temp":"temperature","ph":"pH","waves":"waves","tide":"tide","oxygen":"dissolved oxygen","ok":"ok","warn":"watch","alert":"alert","tempAnomaly":"Sea temperature well above seasonal baseline","acidification":"Low pH — acidification watch","roughSea":"Rough sea — significant wave height high","highTide":"Tide well above prediction","lowOxygen":"Low dissolved oxygen — hypoxia watch","summary":"Network summary loads from the local API (/api/demo).","limits":"Honest limits: thresholds are simple and readings are yours — this panel does not replace official oceanographic, meteorological or maritime safety services, navigation warnings, or a harbour authority. Never navigate by this page alone."},
"pt":{"title":"Monitor de Oceanos","subtitle":"Painel de boias: temperatura, pH, ondas e maré com limiares de alerta auditáveis — local e privado.","alertsFor":"Alertas","noAlerts":"Sem alertas — todos os indicadores dentro dos limiares.","temp":"temperatura","ph":"pH","waves":"ondas","tide":"maré","oxygen":"oxigênio dissolvido","ok":"ok","warn":"atenção","alert":"alerta","tempAnomaly":"Temperatura do mar bem acima da média sazonal","acidification":"pH baixo — atenção à acidificação","roughSea":"Mar grosso — altura significativa de ondas alta","highTide":"Maré bem acima do previsto","lowOxygen":"Oxigênio dissolvido baixo — atenção à hipóxia","summary":"O resumo da rede carrega da API local (/api/demo).","limits":"Limites honestos: os limiares são simples e as leituras são suas — este painel não substitui serviços oficiais oceanográficos, meteorológicos ou de segurança marítima, avisos de navegação nem a autoridade portuária. Nunca navegue só por esta página."},
"es":{"title":"Monitor de Océanos","subtitle":"Panel de boyas: temperatura, pH, olas y marea con umbrales de alerta auditables — local y privado.","alertsFor":"Alertas","noAlerts":"Sin alertas: todos los indicadores dentro de los umbrales.","temp":"temperatura","ph":"pH","waves":"olas","tide":"marea","oxygen":"oxígeno disuelto","ok":"ok","warn":"atención","alert":"alerta","tempAnomaly":"Temperatura del mar muy por encima de la media estacional","acidification":"pH bajo: atención a la acidificación","roughSea":"Mar gruesa: altura significativa de olas alta","highTide":"Marea muy por encima de lo previsto","lowOxygen":"Oxígeno disuelto bajo: atención a la hipoxia","summary":"El resumen de la red se carga desde la API local (/api/demo).","limits":"Límites honestos: los umbrales son simples y las lecturas son tuyas; este panel no sustituye a los servicios oficiales oceanográficos, meteorológicos o de seguridad marítima, los avisos de navegación ni la autoridad portuaria. Nunca navegues solo con esta página."}
};
const BUOYS = [
 {name:"Boia Norte",lat:-22.9,lon:-42.0,tempC:27.8,tempBaselineC:25.6,ph:7.92,waveM:1.8,tideM:0.9,tideAnomalyM:0.3,oxygenMgL:6.4},
 {name:"Boia do Canal",lat:-23.4,lon:-44.6,tempC:24.9,tempBaselineC:24.5,ph:8.08,waveM:0.7,tideM:0.6,tideAnomalyM:0.1,oxygenMgL:7.1},
 {name:"Boia Oceânica",lat:-25.1,lon:-45.8,tempC:26.3,tempBaselineC:25.9,ph:7.76,waveM:4.6,tideM:1.4,tideAnomalyM:1.5,oxygenMgL:4.6},
 {name:"Boia da Baía",lat:-22.8,lon:-43.2,tempC:25.7,tempBaselineC:25.1,ph:8.02,waveM:0.4,tideM:0.8,tideAnomalyM:0.2,oxygenMgL:6.9}];
let lang = localStorage.getItem("ara1010-lang") || "en";
let selected = 0;
function assess(b){
 const alerts=[], anomaly=Math.round((b.tempC-b.tempBaselineC)*100)/100;
 if(anomaly>=2)alerts.push(["tempAnomaly","alert",anomaly]);else if(anomaly>=1)alerts.push(["tempAnomaly","warn",anomaly]);
 if(b.ph<7.80)alerts.push(["acidification","alert",b.ph]);else if(b.ph<7.95)alerts.push(["acidification","warn",b.ph]);
 if(b.waveM>=4)alerts.push(["roughSea","alert",b.waveM]);else if(b.waveM>=2.5)alerts.push(["roughSea","warn",b.waveM]);
 if(b.tideAnomalyM>=1.2)alerts.push(["highTide","warn",b.tideAnomalyM]);
 if(b.oxygenMgL<5)alerts.push(["lowOxygen","warn",b.oxygenMgL]);
 const status=alerts.some(a=>a[1]==="alert")?"alert":alerts.length?"warn":"ok";
 return {alerts,status,anomaly};
}
function wave(amp,phase){
 let d="M0 "+(35+amp*Math.sin(phase));
 for(let x=20;x<=880;x+=20)d+=" L"+x+" "+(35+amp*Math.sin(x/70+phase)).toFixed(1);
 return d;
}
function render(){
 const t=I18N[lang];
 document.documentElement.lang = lang==="pt" ? "pt-BR" : lang;
 document.querySelectorAll("[data-i18n]").forEach(el=>el.textContent=t[el.dataset.i18n]);
 document.querySelectorAll(".langs button").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 document.getElementById("buoys").innerHTML=BUOYS.map((b,i)=>{
  const a=assess(b);
  return '<article class="buoy'+(i===selected?" sel":"")+'" data-i="'+i+'"><div class="ring">~</div>'
   +'<div class="name"><span class="dot '+a.status+'"></span>'+b.name+'</div>'
   +'<div class="coords">'+b.lat.toFixed(1)+", "+b.lon.toFixed(1)+" · "+t[a.status]+'</div>'
   +'<div class="big">'+b.tempC.toFixed(1)+'<span class="unit"> °C '+t.temp+" (+"+a.anomaly.toFixed(1)+')</span></div>'
   +'<div class="rows">'+t.ph+" <b>"+b.ph.toFixed(2)+"</b><br>"+t.waves+" <b>"+b.waveM.toFixed(1)+" m</b><br>"
   +t.tide+" <b>"+b.tideM.toFixed(1)+" m</b><br>"+t.oxygen+" <b>"+b.oxygenMgL.toFixed(1)+" mg/L</b></div></article>";
 }).join("");
 document.querySelectorAll(".buoy").forEach(el=>el.onclick=()=>{selected=+el.dataset.i;render();});
 const b=BUOYS[selected], a=assess(b);
 document.getElementById("selName").textContent=b.name;
 document.getElementById("alertList").innerHTML=a.alerts.length
  ? a.alerts.map(x=>'<li><span class="dot '+x[1]+'"></span>'+t[x[0]]+" ("+x[2]+")</li>").join("")
  : "<li>"+t.noAlerts+"</li>";
 const amp=Math.min(30,4+b.waveM*6);
 document.getElementById("wavePath").setAttribute("d",wave(amp,0));
 document.getElementById("wavePath2").setAttribute("d",wave(amp*0.7,2.1));
}
document.querySelectorAll(".langs button").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1010-lang",lang);render();});
render();
fetch("/api/demo").then(r=>r.json()).then(d=>{
 const s=d.summary;
 document.getElementById("summary").textContent=s.buoys+" · ok "+s.ok+" · warn "+s.warn+" · alert "+s.alert+" · pH "+s.meanPh+" · max "+s.maxWaveM+" m";
}).catch(()=>{});
</script></body></html>
"""
