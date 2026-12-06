# -*- coding: utf-8 -*-
"""يبني صفحة /research من ملفات research/Img/001.jpg ... 150.jpg"""
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
SHAPES=['المزدوج','الأقواس','الخطّ والزوايا','الشريطان','المستديرة','المعيّنات','الكلاسيكي','المتقطّع','الزوايا الثقيلة','الموجة',
        'الشرطات','الحلقات','الظل','المثلثات','التقاطع','النقاط','المنحنيات','المتدرّج','الأشرطة','المربّعات',
        'الحاشية الذهبية','زخرفة الأركان','التدرّج الهادئ','الأقواس الرشيقة','المعيّنات الجانبية','الأقواس المزدوجة','الظل الناعم','الخطوط العلوية','النقاط الأنيقة','الخطّان التوأم']
COLORS=['كحلي','عنابي','ذهبي','تركوازي','أخضر']
COVERS=[]
for n in range(1,151):
    s=(n-1)//5; c=(n-1)%5
    COVERS.append({'n':n,'shape':SHAPES[s],'sn':s+1,'color':COLORS[c],'cn':c+1})
groups=[]
for s in range(len(SHAPES)):
    items=[x for x in COVERS if x['sn']==s+1]
    if items: groups.append({'sn':s+1,'name':SHAPES[s],'items':items})

def ar(x):
    return str(x).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))

HTML='''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0b1530">
<title>أغلفة البحث — نُدرس معًا</title>
<meta name="description" content="أغلفة بحث جاهزة: ثلاثون شكلًا، كل شكل بخمسة ألوان، مرقّمة من ١ إلى ١٥٠. اختر رقم الغلاف وأكّده مع المستر مهدي.">
<link rel="icon" type="image/png" href="../icons/icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@600;700;800;900&family=Almarai:wght@400;700;800&display=swap" rel="stylesheet">
<style>
  :root{--ink:#1B2A41;--ink-soft:#3A4B66;--paper:#FBF8F2;--paper-dim:#F1ECE1;--brick:#B8532E;--brick-dark:#94411F;--sage:#5C8368;--gold:#C79A2B;--line:#E4DDD0;--white:#fff;}
  *{box-sizing:border-box;margin:0;padding:0;}
  body{font-family:'Almarai',sans-serif;background:var(--paper);color:var(--ink);min-height:100vh;}
  h1,h2,h3{font-family:'Cairo',sans-serif;}
  a{color:var(--brick);}
  .cv-top{background:var(--ink);color:#fff;padding:14px 20px;display:flex;align-items:center;justify-content:space-between;gap:12px;position:sticky;top:0;z-index:40;}
  .cv-brand{font-family:'Cairo',sans-serif;font-weight:900;font-size:20px;color:#fff;text-decoration:none;}
  .cv-brand span{color:var(--gold);}
  .cv-back{color:#fff;text-decoration:none;font-size:13px;border:1px solid rgba(255,255,255,.35);padding:7px 14px;border-radius:20px;white-space:nowrap;}
  @media (max-width:520px){.cv-top{flex-wrap:wrap;justify-content:center;padding:12px 14px;}.cv-brand{font-size:18px;}.cv-navlinks{width:100%;justify-content:center;}.cv-navlinks a{font-size:12px;padding:6px 10px;}}
  .cv-head{padding:34px 20px 10px;max-width:1080px;margin:0 auto;text-align:center;}
  .cv-head h1{font-size:28px;line-height:1.35;}
  .cv-head p{color:var(--ink-soft);font-size:14.5px;line-height:1.9;margin-top:12px;}
  .cv-rule{width:64px;height:4px;background:var(--brick);border-radius:2px;margin:16px auto 0;}
  .cv-wrap{max-width:1080px;margin:0 auto;padding:16px 16px 60px;}
  .cv-sec{margin-top:34px;}
  .cv-sec-head{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;border-bottom:1px solid var(--line);padding-bottom:8px;}
  .cv-sec-head h2{font-size:19px;}
  .cv-range{font-size:12.5px;color:var(--ink-soft);background:var(--paper-dim);padding:3px 10px;border-radius:20px;}
  .cv-grid{display:flex;flex-direction:column;align-items:center;gap:12px;margin:16px auto 0;width:min(100%,300px);position:relative;}
  .cv-item{position:relative}
  /* شريط الألوان الجانبي: رفيع من فوق وبيتوسّع لتحت */
  .cv-corner{position:absolute;top:0;left:0;width:30px;height:300px;display:flex;flex-direction:column;pointer-events:none;z-index:2;clip-path:polygon(0 0,34% 0,100% 100%,0 100%);}
  .cv-wedge{flex:1 1 0;width:100%;border:0;padding:0;margin:0;background:var(--c);cursor:pointer;pointer-events:auto;opacity:.9;transition:opacity .15s ease;position:relative}
  .cv-wedge:hover,.cv-wedge:focus-visible{opacity:1;outline:none}
  .cv-wedge.is-on{opacity:1}
  .cv-wedge.is-on::after{content:'';position:absolute;inset:0;box-shadow:inset 0 0 0 2px #fff,inset 0 0 0 3px rgba(0,0,0,.18)}
  .cv-wedge span{display:none}
  .cv-item{position:relative}
  .cv-item{position:relative}
  .cv-item{background:none;border:0;padding:0;text-align:center;cursor:pointer;font-family:inherit;width:min(100%,300px);display:none;}
  .cv-item.is-on{display:block;}
  
  .cv-item{position:relative}

  .cv-item{background:none;border:0;padding:0;text-align:center;cursor:pointer;font-family:inherit;width:min(100%,300px);display:none;}
  .cv-item.is-on{display:block;}
  
  .cv-item{position:relative}
  
  .cv-item img{display:block;width:100%;height:auto;border:1px solid var(--line);border-radius:8px;background:#fff;transition:transform .16s ease,box-shadow .16s ease;}
  .cv-item:hover img{transform:translateY(-3px);box-shadow:0 12px 24px rgba(27,42,65,.14);}
  .cv-cap{display:block;margin-top:6px;font-size:13px;color:var(--ink-soft);}
  .cv-cap b{color:var(--ink);font-weight:800;}
  dialog{border:0;border-radius:14px;padding:0;max-width:420px;width:calc(100% - 28px);background:var(--white);color:var(--ink);}
  dialog::backdrop{background:rgba(11,21,48,.62);}
  .cv-d{padding:18px 18px 22px;display:grid;gap:12px;text-align:center;position:relative;}
  .cv-x{position:absolute;top:6px;left:10px;background:none;border:0;font-size:28px;line-height:1;color:var(--ink-soft);cursor:pointer;}
  .cv-d img{width:100%;height:auto;border-radius:8px;border:1px solid var(--line);}
  .cv-num{font-family:'Cairo',sans-serif;font-weight:800;font-size:19px;}
  .cv-warn{background:#FBF1DC;color:#6B4E12;border:1px solid #EBD9B4;border-radius:8px;padding:11px 13px;font-size:14.5px;line-height:1.7;}
  .cv-specs{text-align:right;font-size:14px;color:var(--ink-soft);line-height:1.9;border-top:1px dashed var(--line);padding-top:12px;}
  .cv-specs b{display:block;color:var(--ink);font-family:'Cairo',sans-serif;font-size:15px;margin-bottom:6px;}
  .cv-specs ul{list-style:none;margin-top:8px;}
  .cv-specs li{padding-right:16px;position:relative;}
  .cv-specs li::before{content:'—';position:absolute;right:0;color:var(--gold);}
  .cv-wa{display:block;background:#1f7a3d;color:#fff;text-decoration:none;padding:13px 18px;border-radius:8px;font-weight:800;font-size:15px;font-family:'Cairo',sans-serif;}

  /* ===== فلتر + مفضلة + عداد ===== */
  .cv-tools{max-width:1080px;margin:18px auto 0;padding:0 16px;display:flex;gap:10px;flex-wrap:wrap;align-items:center;justify-content:center;}
  .cv-tools select,.cv-tools button{font-family:'Cairo',sans-serif;font-size:14px;border:1px solid var(--line);background:#fff;color:var(--ink);padding:9px 14px;border-radius:22px;cursor:pointer;}
  .cv-tools select{max-width:210px;}
  .cv-tools button.on{background:var(--ink);color:#fff;border-color:var(--ink);}
  .cv-chip{display:inline-flex;align-items:center;gap:6px;}
  .cv-dot{width:14px;height:14px;border-radius:50%;display:inline-block;border:1px solid rgba(0,0,0,.12);}
  .cv-count{font-size:13px;color:var(--ink-soft);margin:10px auto 0;text-align:center;font-family:'Almarai',sans-serif;}
  .cv-stat{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;font-size:12.5px;color:var(--ink-soft);margin-top:8px;}
  .cv-fav{position:absolute;top:8px;right:8px;z-index:3;border:0;background:rgba(255,255,255,.92);width:34px;height:34px;border-radius:50%;cursor:pointer;font-size:17px;line-height:1;display:grid;place-items:center;box-shadow:0 1px 4px rgba(0,0,0,.18);color:#B8532E;}
  .cv-fav.is-on{background:var(--brick);color:#fff;}
  .cv-empty{display:none;text-align:center;color:var(--ink-soft);padding:40px 16px;font-size:15px;}
  .cv-favbtn{display:block;width:100%;margin-top:4px;border:1px solid var(--brick);background:#fff;color:var(--brick);font-family:'Cairo',sans-serif;font-weight:800;font-size:14px;padding:11px;border-radius:8px;cursor:pointer;}
  .cv-favbtn.is-on{background:var(--brick);color:#fff;}
  .cv-hits{font-size:12.5px;color:var(--ink-soft);margin-top:2px;}
  #cv-top-dialog{margin:auto;border:0;border-radius:16px;padding:0;max-width:420px;width:calc(100% - 28px);background:var(--paper);color:var(--ink);}
  #cv-top-dialog .cv-d{max-height:78vh;overflow:auto;padding:18px 16px 20px;text-align:right;position:relative;}
  #cv-top-dialog .cv-x{left:8px;right:auto;position:absolute;top:8px;border:0;background:none;font-family:'Cairo',sans-serif;font-size:13px;line-height:1;color:var(--ink-soft);cursor:pointer;padding:6px 8px;}
  .cv-rank{list-style:none;text-align:right;margin-top:10px;}
  .cv-rank li{display:flex;justify-content:space-between;gap:10px;padding:9px 0;border-bottom:1px solid var(--line);font-size:14px;}
  .cv-rank b{color:var(--ink);font-family:'Cairo',sans-serif;}
  .cv-navlinks{display:flex;gap:8px;}
  .cv-navlinks a{color:#fff;text-decoration:none;font-size:13px;border:1px solid rgba(255,255,255,.35);padding:7px 12px;border-radius:20px;white-space:nowrap;}
  .cv-note{max-width:1080px;margin:40px auto 0;padding:0 16px;font-size:12.5px;color:var(--ink-soft);text-align:center;line-height:1.9;}
</style>
</head>
<body>
<header class="cv-top">
  <a class="cv-brand" href="../">نُدرس <span>معًا</span></a>
  <div class="cv-navlinks">
    <a href="request.html">طلب غلاف</a>
    <a href="templates.html">نماذج جاهزة</a>
    <a href="../">رجوع للمنصة</a>
  </div>
</header>
<div class="cv-head">
  <h1>أغلفة البحث</h1>
  <p>__COUNT__ غلافًا: __SHAPES__ شكلًا، كل شكل بخمسة ألوان. رقم الغلاف = (رقم الشكل − ١) × ٥ + رقم اللون، والألوان بترتيبها: ١ كحلي، ٢ عنابي، ٣ ذهبي، ٤ تركوازي، ٥ أخضر. اضغط على أي غلاف تشوف تفاصيله وطريقة تأكيده.</p>
  <div class="cv-rule"></div>
</div>

<div class="cv-tools" role="group" aria-label="فلتر الأغلفة">
  <select id="cv-shape" aria-label="الشكل">
    <option value="all">كل الأشكال (__SHAPES__)</option>
    __SHAPEOPTS__
  </select>
  <span id="cv-colors" style="display:flex;gap:8px;flex-wrap:wrap;justify-content:center;"></span>
  <button type="button" id="cv-favonly">★ مفضلتي (<span id="cv-favcount">0</span>)</button>
  <button type="button" id="cv-top">▲ الأكثر فتحًا</button>
</div>
<p class="cv-count" id="cv-count"></p>
<p class="cv-stat" id="cv-stat"></p>
<div class="cv-empty" id="cv-empty">مفيش أغلفة مطابقة للفلتر ده. جرّب «كل الأشكال».</div>
<main class="cv-wrap">
__SECTIONS__
</main>
<p class="cv-note">الأرقام مطابقة لترتيب الكتالوج: الشكل ١٢ «الحلقات» بالذهبي هو ٥٨، والشكل ١٧ «المنحنيات» بالكحلي هو ٨١. الصور هنا للاختيار، والملفات بجودة الطباعة عند المستر مهدي.</p>
<dialog id="cv-dialog">
  <div class="cv-d">
    <button class="cv-x" type="button" aria-label="إغلاق">&times;</button>
    <img id="cv-img" alt="">
    <p class="cv-num" id="cv-title"></p>
    <p class="cv-warn">لازم تأكد اختيارك مع المستر مهدي قبل ما تبدأ.</p>
    <button type="button" class="cv-favbtn" id="cv-favbtn">☆ أضف للمفضلة</button>
    <p class="cv-hits" id="cv-hits"></p>
    <div class="cv-specs">
      <b>تفاصيل البحث</b>
      اللي هيتكتب على الغلاف:
      <ul>
        <li>عنوان البحث</li>
        <li>إعداد الباحث</li>
        <li>إشراف</li>
        <li>الكلية والجامعة</li>
        <li>العام الدراسي</li>
      </ul>
    </div>
    <a class="cv-wa" id="cv-wa" href="#" target="_blank" rel="noreferrer">أكد اختيارك مع المستر</a>
  </div>
</dialog>
<script>
const WA='201007586279';
function arabic(v){return String(v).replace(/[0-9]/g,function(d){return '٠١٢٣٤٥٦٧٨٩'[d];});}
const AR=function(v){return String(v).replace(/[0-9]/g,function(d){return '٠١٢٣٤٥٦٧٨٩'[d];});};
const dlg=document.getElementById('cv-dialog');
document.querySelectorAll('.cv-item').forEach(function(b){
  b.addEventListener('click',function(){
    const n=b.dataset.n, shape=b.dataset.shape, color=b.dataset.color;
    document.getElementById('cv-img').src=b.querySelector('img').src;
    document.getElementById('cv-img').alt='غلاف رقم '+n;
    document.getElementById('cv-title').textContent=AR(n)+' · '+shape+' · '+color;
    history.replaceState(null,'','#'+n);
    document.getElementById('cv-wa').href='https://wa.me/'+WA+'?text='+encodeURIComponent('السلام عليكم مستر مهدي، عايز أحجز غلاف البحث رقم '+n+' ('+shape+' - '+color+').');
    dlg.showModal();
    var fb=document.getElementById('cv-favbtn');
    if(fb){ fb.dataset.n=n; paintFavs();
      fb.onclick=function(){ favToggle(n); };
    }
    var hl=document.getElementById('cv-hits');
    var sec=b.closest('.cv-sec'); if(sec&&sec.dataset.sn) cntHit('s-'+sec.dataset.sn);
    if(hl){ hl.textContent=''; cntHit('c-'+n).then(function(d){ if(d&&typeof d.value==='number') hl.textContent='فتحته '+AR(d.value)+' مرة'; }); }
  });
});
const HEX={'كحلي':'#3B3A9E','عنابي':'#7B2229','ذهبي':'#8A6D3B','تركوازي':'#0F6B6B','أخضر':'#2E6B3A'};
document.querySelectorAll('.cv-sec').forEach(function(sec){
  const grid=sec.querySelector('.cv-grid');
  const items=[].slice.call(grid.querySelectorAll('.cv-item'));
  items.forEach(function(b,i){ if(i===0) b.classList.add('is-on'); });
  const row=document.createElement('div');
  row.className='cv-corner';
  row.setAttribute('role','group');
  row.setAttribute('aria-label','ألوان الشكل');
  items.forEach(function(b,i){
    const color=b.dataset.color, n=b.dataset.n;
    const sw=document.createElement('button');
    sw.type='button';
    sw.className='cv-wedge w'+i+(i===0?' is-on':'');
    sw.style.setProperty('--c',HEX[color]||'#888');
    sw.dataset.num=n; sw.dataset.name=color;
    sw.setAttribute('aria-label','اللون '+color+' — غلاف رقم '+n);
    sw.innerHTML='<span>'+arabic(n)+'</span>';
    sw.addEventListener('click',function(){
      items.forEach(function(o){o.classList.remove('is-on');});
      [].slice.call(row.children).forEach(function(o){o.classList.remove('is-on');});
      b.classList.add('is-on');
      sw.classList.add('is-on');
      sizeStrip(sec);
    });
    row.appendChild(sw);
  });
  grid.appendChild(row);
});
function sizeStrip(sec){
  var row=sec.querySelector('.cv-corner'); if(!row) return;
  var it=sec.querySelector('.cv-item.is-on')||sec.querySelector('.cv-item');
  var im=it&&it.querySelector('img'); if(!im) return;
  var h=im.getBoundingClientRect().height;
  if(h>40) row.style.height=Math.round(h)+'px';
}
function sizeStrips(){ document.querySelectorAll('.cv-sec').forEach(sizeStrip); }
window.addEventListener('load',sizeStrips);
window.addEventListener('resize',sizeStrips);
document.querySelectorAll('.cv-item img').forEach(function(im){
  im.addEventListener('load',function(){ var s=im.closest('.cv-sec'); if(s) sizeStrip(s); });
});
document.querySelector('.cv-x').addEventListener('click',function(){dlg.close();history.replaceState(null,'',location.pathname);});
var IMG_ALTS=['/research/Img/','../research/Img/','img/','Img/'];
document.querySelectorAll('.cv-item img').forEach(function(im){
  im.addEventListener('error',function(){
    var i=parseInt(im.dataset.a||'0',10);
    while(i<IMG_ALTS.length){ var u=IMG_ALTS[i]+im.dataset.n+'.jpg'; i++; if(im.src.indexOf(u.replace(/^\//,''))===-1){ im.dataset.a=String(i); im.src=u; return; } }
  });
});
function openFromHash(){const h=(location.hash||'').replace('#','');const b=document.querySelector('.cv-item[data-n="'+h+'"]');if(b)b.click();}
window.addEventListener('load',openFromHash);

/* ===== فلتر + مفضلة + عداد (إضافي، مابيغيّرش أي حاجة موجودة) ===== */
const HEX2={'كحلي':'#3B3A9E','عنابي':'#7B2229','ذهبي':'#8A6D3B','تركوازي':'#0F6B6B','أخضر':'#2E6B3A'};
const FAV_KEY='nm_cov_favs';
const CNT_KEY='nm_cov_cnt';
function favList(){try{return (JSON.parse(localStorage.getItem(FAV_KEY)||'[]')||[]).map(Number).filter(function(x){return x>=1&&x<=150;});}catch(e){return [];}}
function favSave(a){try{localStorage.setItem(FAV_KEY,JSON.stringify(a));}catch(e){}}
function favHas(n){return favList().indexOf(Number(n))>=0;}
function favToggle(n){
  var a=favList(), i=a.indexOf(Number(n));
  if(i>=0) a.splice(i,1); else a.push(Number(n));
  favSave(a); paintFavs();
}
function paintFavs(){
  document.querySelectorAll('.cv-fav').forEach(function(b){
    var on=favHas(b.dataset.n);
    b.classList.toggle('is-on',on);
    b.setAttribute('aria-pressed',on?'true':'false');
    b.textContent=on?'★':'☆';
  });
  var el=document.getElementById('cv-favcount'); if(el) el.textContent=AR(favList().length);
  var fb=document.getElementById('cv-favbtn');
  if(fb&&fb.dataset.n){var on=favHas(fb.dataset.n);fb.classList.toggle('is-on',on);fb.textContent=on?'★ في مفضلتك':'☆ أضف للمفضلة';}
}
/* عدّاد محلي بالكامل: بيتسجل في متصفح الزائر نفسه، مفيش أي خدمة خارجية ولا إنترنت */
function cntRead(){try{return JSON.parse(localStorage.getItem(CNT_KEY)||'{}')||{};}catch(e){return {};}}
function cntWrite(o){try{localStorage.setItem(CNT_KEY,JSON.stringify(o));}catch(e){}}
function cntHit(key){ var o=cntRead(); o[key]=(Number(o[key])||0)+1; cntWrite(o); return Promise.resolve({value:o[key]}); }
function cntGet(key){ var o=cntRead(); return Promise.resolve({value:Number(o[key])||0}); }
(function(){
  var v=document.getElementById('cv-stat');
  var seen=false; try{seen=!!sessionStorage.getItem('nm_cov_seen');}catch(e){}
  var p=seen?cntGet('visits'):cntHit('visits');
  p.then(function(d){ if(d&&typeof d.value==='number'&&v) v.innerHTML='<span>◉ زياراتك للصفحة: '+AR(d.value)+'</span>'; });
  try{sessionStorage.setItem('nm_cov_seen','1');}catch(e){}
})();
/* الفلتر */
var state={shape:'all',color:'all',favOnly:false};
function secList(){return [].slice.call(document.querySelectorAll('.cv-sec'));}
function pickColor(sec,cn){
  var items=[].slice.call(sec.querySelectorAll('.cv-item'));
  var row=sec.querySelector('.cv-corner');
  items.forEach(function(b){
    var on=Number(b.dataset.cn)===cn;
    b.classList.toggle('is-on',on);
  });
  if(row) [].slice.call(row.children).forEach(function(w,i){ w.classList.toggle('is-on',i===cn-1); });
  sizeStrip(sec);
}
function sectionFavColor(sec){
  var a=favList(), items=[].slice.call(sec.querySelectorAll('.cv-item'));
  for(var i=items.length-1;i>=0;i--){ if(a.indexOf(Number(items[i].dataset.n))>=0) return Number(items[i].dataset.cn); }
  return null;
}
function applyFilters(){
  var shown=0;
  secList().forEach(function(sec){
    var sn=Number(sec.dataset.sn);
    var hasFav=sectionFavColor(sec)!==null;
    var vis=(state.shape==='all'||state.shape===sn)&&(!state.favOnly||hasFav);
    sec.style.display=vis?'':'none';
    if(!vis) return;
    shown++;
    if(state.favOnly&&hasFav){ pickColor(sec,sectionFavColor(sec)); }
    else if(state.color!=='all'){ pickColor(sec,state.color); }
  });
  var e=document.getElementById('cv-empty'); if(e) e.style.display=shown?'none':'block';
  var c=document.getElementById('cv-count');
  if(c) c.textContent=(state.shape==='all'?'كل الأشكال':('الشكل '+AR(state.shape)))+' · '+(state.color==='all'?'كل الألوان':(['كحلي','عنابي','ذهبي','تركوازي','أخضر'][state.color-1]))+' · '+AR(shown)+' شكل ظاهر';
}
(function buildFilters(){
  var cs=document.getElementById('cv-colors');
  if(cs){
    var names=['كحلي','عنابي','ذهبي','تركوازي','أخضر'];
    var all=document.createElement('button'); all.type='button'; all.className='on'; all.textContent='كل الألوان';
    all.addEventListener('click',function(){state.color='all';[].slice.call(cs.children).forEach(function(x){x.classList.remove('on');});all.classList.add('on');applyFilters();});
    cs.appendChild(all);
    names.forEach(function(nm,i){
      var b=document.createElement('button'); b.type='button'; b.className='cv-chip';
      b.innerHTML='<span class="cv-dot" style="background:'+HEX2[nm]+'"></span>'+nm;
      b.addEventListener('click',function(){
        state.color=i+1;
        [].slice.call(cs.children).forEach(function(x){x.classList.remove('on');});
        b.classList.add('on'); applyFilters();
      });
      cs.appendChild(b);
    });
  }
  var sel=document.getElementById('cv-shape');
  if(sel) sel.addEventListener('change',function(){state.shape=sel.value==='all'?'all':Number(sel.value);applyFilters();});
  var fo=document.getElementById('cv-favonly');
  if(fo) fo.addEventListener('click',function(){state.favOnly=!state.favOnly;fo.classList.toggle('on',state.favOnly);applyFilters();});
})();
/* نجمة المفضلة على كل غلاف */
secList().forEach(function(sec){
  [].slice.call(sec.querySelectorAll('.cv-item')).forEach(function(b){
    if(b.querySelector('.cv-fav')) return;
    var f=document.createElement('button');
    f.type='button'; f.className='cv-fav'; f.dataset.n=b.dataset.n;
    f.setAttribute('aria-label','أضف الغلاف رقم '+b.dataset.n+' للمفضلة');
    f.textContent='☆';
    f.addEventListener('click',function(ev){ev.stopPropagation();ev.preventDefault();favToggle(b.dataset.n);});
    b.appendChild(f);
  });
});
paintFavs();
/* لوحة الأكثر فتحًا */
(function(){
  var btn=document.getElementById('cv-top');
  if(!btn) return;
  btn.addEventListener('click',function(){
    var d=document.createElement('dialog'); d.id='cv-top-dialog';
    d.innerHTML='<div class="cv-d"><button class="cv-x" type="button" aria-label="إغلاق">إغلاق</button><p class="cv-num">▲ الأكثر فتحًا</p><p class="cv-hits" id="cv-top-note">أكتر الأشكال اللي انت فتحتها (محفوظة على جهازك انت بس)</p><ul class="cv-rank" id="cv-rank"></ul></div>';
    document.body.appendChild(d);
    d.querySelector('.cv-x').addEventListener('click',function(){d.close();d.remove();});
    d.showModal();
    var secs=secList();
    Promise.all(secs.map(function(sec){
      return cntGet('s-'+sec.dataset.sn).then(function(r){return {sn:Number(sec.dataset.sn),name:sec.querySelector('h2')?sec.querySelector('h2').textContent.replace(/^الشكل\s*[٠-٩0-9]+\s*:\s*/,''):('الشكل '+sec.dataset.sn),v:(r&&typeof r.value==='number')?r.value:0};}).catch(function(){return {sn:Number(sec.dataset.sn),name:'',v:0};});
    })).then(function(rows){
      rows=rows.filter(function(x){return x.v>0;}).sort(function(a,b){return b.v-a.v;}).slice(0,5);
      var ul=d.querySelector('#cv-rank');
      if(!rows.length){ d.querySelector('#cv-top-note').textContent='لسه مفيش اختيارات متسجلة على الجهاز ده.'; return; }
      d.querySelector('#cv-top-note').textContent='أكتر الأشكال اللي انت فتحتها (كل الألوان مع بعض، على جهازك)';
      ul.innerHTML=rows.map(function(x,i){
        return '<li><span>'+(i+1)+'. '+x.name+'</span><b>'+(x.v===1?'مرة واحدة':(x.v===2?'مرتين':AR(x.v)+' مرات'))+'</b></li>';
      }).join('');
    });
  });
})();
window.addEventListener('load',function(){applyFilters();paintFavs();});

dlg.addEventListener('click',function(e){if(e.target===dlg)dlg.close();});
</script>
</body>
</html>
'''
secs=[]
for g in groups:
    items='\n'.join(
        '      <button class="cv-item" type="button" data-n="%d" data-cn="%d" data-shape="%s" data-color="%s" aria-label="غلاف رقم %d: %s بلون %s">\n        <img src="Img/%03d.jpg" data-n="%03d" alt="غلاف رقم %d: شكل %s بلون %s" loading="lazy" decoding="async">\n        <span class="cv-cap"><b>%s</b> · %s</span>\n      </button>'%(
            c['n'],c['cn'],c['shape'],c['color'],c['n'],c['shape'],c['color'],c['n'],c['n'],c['n'],c['shape'],c['color'],ar(c['n']),c['color'])
        for c in g['items'])
    secs.append('  <section class="cv-sec" data-sn="%d">\n    <div class="cv-sec-head"><h2>الشكل %s: %s</h2><span class="cv-range">من %s إلى %s</span></div>\n    <div class="cv-grid">\n%s\n    </div>\n  </section>'%(
        g['sn'],ar(g['sn']),g['name'],ar(g['items'][0]['n']),ar(g['items'][-1]['n']),items))
shapeopts='\n'.join('    <option value="%d">الشكل %s: %s</option>'%(g['sn'],ar(g['sn']),g['name']) for g in groups)
out=HTML.replace('__COUNT__',ar(len(COVERS))).replace('__SHAPES__',ar(len(groups))).replace('__SHAPEOPTS__',shapeopts).replace('__SECTIONS__','\n'.join(secs))
open(os.path.join(HERE,'index.html'),'w',encoding='utf-8').write(out)
print('covers',len(COVERS),'groups',len(groups),'bytes',len(out))
