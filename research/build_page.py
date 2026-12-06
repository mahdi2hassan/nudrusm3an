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
  .cv-corner{filter:drop-shadow(0 2px 5px rgba(0,0,0,.22));position:absolute;top:0;left:0;width:132px;height:132px;pointer-events:none;z-index:2}
  .cv-wedge{position:absolute;inset:0;border:0;padding:0;cursor:pointer;pointer-events:auto;background:var(--c);opacity:.82;transition:opacity .15s ease,filter .15s ease}
  .cv-wedge.is-on{opacity:1}
  .cv-wedge.is-on span{background:#fff;color:#14120e;border-radius:999px;padding:1px 5px;text-shadow:none}
  .cv-wedge span{position:absolute;font-size:11px;font-weight:800;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.6);transform:translate(-50%,-50%)}
  .cv-wedge.w0{clip-path:polygon(0 0,110.0px 0.0px,104.6px 34.0px)}
  .cv-wedge.w0.is-on{clip-path:polygon(0 0,130.0px 0.0px,123.6px 40.2px)}
  .cv-wedge.w0 span{left:59px;top:9px}
  .cv-wedge.w1{clip-path:polygon(0 0,104.6px 34.0px,89.0px 64.7px)}
  .cv-wedge.w1.is-on{clip-path:polygon(0 0,123.6px 40.2px,105.2px 76.4px)}
  .cv-wedge.w1 span{left:53px;top:27px}
  .cv-wedge.w2{clip-path:polygon(0 0,89.0px 64.7px,64.7px 89.0px)}
  .cv-wedge.w2.is-on{clip-path:polygon(0 0,105.2px 76.4px,76.4px 105.2px)}
  .cv-wedge.w2 span{left:42px;top:42px}
  .cv-wedge.w3{clip-path:polygon(0 0,64.7px 89.0px,34.0px 104.6px)}
  .cv-wedge.w3.is-on{clip-path:polygon(0 0,76.4px 105.2px,40.2px 123.6px)}
  .cv-wedge.w3 span{left:27px;top:53px}
  .cv-wedge.w4{clip-path:polygon(0 0,34.0px 104.6px,0.0px 110.0px)}
  .cv-wedge.w4.is-on{clip-path:polygon(0 0,40.2px 123.6px,0.0px 130.0px)}
  .cv-wedge.w4 span{left:9px;top:59px}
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
  .cv-note{max-width:1080px;margin:40px auto 0;padding:0 16px;font-size:12.5px;color:var(--ink-soft);text-align:center;line-height:1.9;}
</style>
</head>
<body>
<header class="cv-top">
  <a class="cv-brand" href="../">نُدرس <span>معًا</span></a>
  <a class="cv-back" href="../">رجوع للمنصة</a>
</header>
<div class="cv-head">
  <h1>أغلفة البحث</h1>
  <p>__COUNT__ غلافًا: __SHAPES__ شكلًا، كل شكل بخمسة ألوان. رقم الغلاف = (رقم الشكل − ١) × ٥ + رقم اللون، والألوان بترتيبها: ١ كحلي، ٢ عنابي، ٣ ذهبي، ٤ تركوازي، ٥ أخضر. اضغط على أي غلاف تشوف تفاصيله وطريقة تأكيده.</p>
  <div class="cv-rule"></div>
</div>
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
      b.classList.add('is-on');
      sw.classList.add('is-on');
    });
    row.appendChild(sw);
  });
  grid.appendChild(row);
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
dlg.addEventListener('click',function(e){if(e.target===dlg)dlg.close();});
</script>
</body>
</html>
'''
secs=[]
for g in groups:
    items='\n'.join(
        '      <button class="cv-item" type="button" data-n="%d" data-shape="%s" data-color="%s" aria-label="غلاف رقم %d: %s بلون %s">\n        <img src="Img/%03d.jpg" data-n="%03d" alt="غلاف رقم %d: شكل %s بلون %s" loading="lazy" decoding="async">\n        <span class="cv-cap"><b>%s</b> · %s</span>\n      </button>'%(
            c['n'],c['shape'],c['color'],c['n'],c['shape'],c['color'],c['n'],c['n'],c['n'],c['shape'],c['color'],ar(c['n']),c['color'])
        for c in g['items'])
    secs.append('  <section class="cv-sec">\n    <div class="cv-sec-head"><h2>الشكل %s: %s</h2><span class="cv-range">من %s إلى %s</span></div>\n    <div class="cv-grid">\n%s\n    </div>\n  </section>'%(
        ar(g['sn']),g['name'],ar(g['items'][0]['n']),ar(g['items'][-1]['n']),items))
out=HTML.replace('__COUNT__',ar(len(COVERS))).replace('__SHAPES__',ar(len(groups))).replace('__SECTIONS__','\n'.join(secs))
open(os.path.join(HERE,'index.html'),'w',encoding='utf-8').write(out)
print('covers',len(COVERS),'groups',len(groups),'bytes',len(out))
