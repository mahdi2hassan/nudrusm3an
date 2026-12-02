/* تنظيم تبويبات لوحة الأدمن في مجموعات قابلة للطي + بحث. لا يغيّر أي تبويب أو لوحة، بس يعيد ترتيب الأزرار. */
(function(){
  const nameOf = b => { const m = /switchTab\('([^']+)'/.exec(b.getAttribute('onclick') || ''); return m ? m[1] : ''; };
  const mobile = () => window.matchMedia('(max-width:1023px)').matches;
  function build(){
    const bar = document.querySelector('.tabs'); if(!bar || bar.dataset.grouped) return;
    if(!bar.querySelector('.tab-group')) return;
    bar.dataset.grouped = '1';
    const wrap = document.createElement('div'); wrap.className = 'tg-wrap';
    const search = document.createElement('input'); search.type = 'search'; search.className = 'tg-search'; search.placeholder = '🔎 دوّر على قسم'; wrap.appendChild(search);
    let g = null; const groups = [];
    [].slice.call(bar.children).forEach(el => {
      if(el.classList.contains('tab-group')){ g = { title: el.textContent.trim(), tabs: [] }; groups.push(g); }
      else if(el.classList.contains('tab') && g){ g.tabs.push(el); }
    });
    const saved = localStorage.getItem('adminNavOpen') || '';
    groups.forEach((gr, i) => {
      if(!gr.tabs.length) return;
      const box = document.createElement('div'); box.className = 'tg'; box.dataset.id = String(i);
      const sp = gr.title.indexOf(' '); const ic = sp > 0 ? gr.title.slice(0, sp) : '📁', tt = sp > 0 ? gr.title.slice(sp + 1) : gr.title;
      const h = document.createElement('button'); h.type = 'button'; h.className = 'tg-h'; h.innerHTML = '<span class="tg-i">' + ic + '</span><span class="tg-t">' + tt + '</span><span class="tg-c">' + gr.tabs.length + '</span>';
      const b = document.createElement('div'); b.className = 'tg-b'; gr.tabs.forEach(t => b.appendChild(t));
      h.onclick = () => { const open = !box.classList.contains('open'); if(mobile()) wrap.querySelectorAll('.tg.open').forEach(x => x.classList.remove('open')); box.classList.toggle('open', open); if(open) localStorage.setItem('adminNavOpen', box.dataset.id); };
      box.appendChild(h); box.appendChild(b); wrap.appendChild(box);
    });
    [].slice.call(bar.children).forEach(el => { if(el.classList.contains('tab-group') || el.classList.contains('tab-search')) el.remove(); });
    bar.appendChild(wrap);
    const openFor = btn => { const x = btn && btn.closest('.tg'); if(x){ if(mobile()) wrap.querySelectorAll('.tg.open').forEach(y => y.classList.remove('open')); x.classList.add('open'); } };
    openFor(bar.querySelector('.tab.active'));
    if(!wrap.querySelector('.tg.open')){ const f = wrap.querySelector('.tg[data-id="' + saved + '"]') || wrap.querySelector('.tg'); if(f) f.classList.add('open'); }
    bar.addEventListener('click', e => { const t = e.target.closest('.tab'); if(t) openFor(t); });
    search.addEventListener('input', () => {
      const q = search.value.trim().toLowerCase();
      wrap.querySelectorAll('.tg').forEach(x => { let any = false; x.querySelectorAll('.tab').forEach(t => { const hit = !q || t.textContent.toLowerCase().includes(q); t.style.display = hit ? '' : 'none'; if(hit) any = true; }); x.style.display = any ? '' : 'none'; if(q && any) x.classList.add('open'); });
    });
  }
  const css = document.createElement('style'); css.textContent = `
/* تنسيق أوائل بلس: قائمة بيضاء، مجموعات كحلي، تاب نشط كحلي بيل */
.tg-wrap{display:flex;flex-direction:column;gap:6px;width:100%}
.tg-search{width:100%;box-sizing:border-box;min-height:46px;padding:0 14px;border-radius:12px;border:1.5px solid #e5e9f0;background:#f3f5f9;color:#0f172a;font:inherit;font-size:13.5px}
.tg-search::placeholder{color:#94a3b8}
.tg-h{display:flex;align-items:center;gap:10px;width:100%;min-height:44px;padding:0 12px;border:0;border-radius:12px;background:transparent;color:#1a3270;font:inherit;font-weight:800;font-size:13.5px;cursor:pointer;text-align:start}
.tg-h:hover{background:#eef2fb}.tg-i{font-size:17px}.tg-t{flex:1}
.tg-c{font-size:11px;background:#e0f2fe;color:#142857;border-radius:999px;padding:1px 8px;font-weight:800}
.tg-h::after{content:'';width:8px;height:8px;border:solid #1a3270;border-width:0 2px 2px 0;transform:rotate(45deg);opacity:.7;transition:transform .2s}.tg.open>.tg-h::after{transform:rotate(-135deg)}
.tg.open>.tg-h{background:#eef2fb}
.tg-b{display:none;flex-direction:column;gap:2px;padding:2px 0 8px;margin-inline-start:14px;border-inline-start:2px solid #e5e9f0}
.tg.open>.tg-b{display:flex}
@media (min-width:1024px){
  #dash{padding-inline-start:28px !important; padding-left:296px !important}
  .tabs[data-grouped]{inset-inline-start:auto !important; left:12px !important; right:auto !important; top:12px !important; bottom:12px !important; height:auto !important; width:264px !important;
    border-radius:20px; background:#fff !important; border:1px solid #e5e9f0; box-shadow:0 2px 14px rgba(30,64,175,.1)}
  .tabs[data-grouped]::before{inset-inline:auto; right:20px; left:auto; color:#1a3270}
  .tabs[data-grouped] .tab.active::before{display:none}
  .tabs[data-grouped] .tab{color:#64748b}
  .tabs[data-grouped] .tab:hover{background:#eef2fb;color:#1a3270}
  .tabs[data-grouped] .tab.active{background:linear-gradient(135deg,#1a3270,#142857) !important; color:#fff !important; box-shadow:0 6px 14px -4px rgba(26,50,112,.5) !important}
  .tabs[data-grouped] .tab.active .icon{color:#f0c040 !important}
  .tg-search{background:#f3f5f9; border-color:#e5e9f0}
  html[data-theme=dark] .tabs[data-grouped]{background:#121c36 !important;border-color:#233152}
  html[data-theme=dark] .tg-h,html[data-theme=dark] .tg-c{color:#c9d4f0} html[data-theme=dark] .tg-search{background:#0d1630;color:#e8eeff;border-color:#2f4170}
}
@media (min-width:1024px){ .tabs::after{display:none} .tabs{padding-top:70px !important} .tg-b .tab{padding:0 12px;min-height:42px;font-size:13.5px} }
`;
  document.head.appendChild(css);
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', () => setTimeout(build, 0)); else setTimeout(build, 0);
})();
