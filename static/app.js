'use strict';
const $ = id => document.getElementById(id);
const keys = ['subject', 'school', 'passed', 'absence_band', 'search'];
const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');
let page = 1, data, version = 0, controller, paused = reduceMotion.matches;
const captions = {
 subject: 'Median, spread and extreme marks in each selected subject. Each point represents a course record.',
 outcome: 'Share of course records with G3 ≥ 10 out of 20. Group sizes can differ.',
 attendance: 'Recorded absences versus final marks. Overlapping points can represent multiple course records.',
 distribution: 'Number of course records at each final mark, including valid zero grades.',
 progress: 'Mean marks across the first period, second period and final assessment for the selected records.',
 correlation: 'Pearson correlation in the selected sample. Constant columns appear blank. Association does not establish cause.'
};
function params() { const q = new URLSearchParams(); keys.forEach(k => { if ($(k).value) q.set(k, $(k).value); }); return q; }
function fmt(v, digits=0) { return v == null ? '—' : Number(v).toLocaleString(undefined, {minimumFractionDigits:digits, maximumFractionDigits:digits}); }
async function getJSON(url, signal) { const r = await fetch(url, {signal}); if (!r.ok) { const d = await r.json().catch(() => ({})); throw Error(d.error || `Request failed (${r.status})`); } return r.json(); }
function td(value, tag='td') { const cell=document.createElement(tag); cell.textContent=value ?? '—'; return cell; }
function count(id, value, digits=0, suffix='') {
 const el=$(id), started=performance.now();
 if (value==null || reduceMotion.matches || paused) {el.textContent=fmt(value,digits)+(value==null?'':suffix); return;}
 const revision=version;
 function draw(now) { if(revision!==version)return; const t=Math.min((now-started)/650,1); el.textContent=fmt(value*(1-Math.pow(1-t,3)),digits)+suffix; if(t<1)requestAnimationFrame(draw); }
 requestAnimationFrame(draw);
}
function renderRecords(d) {
 const body=$('record-rows'); body.replaceChildren();
 d.rows.forEach(row => {const tr=document.createElement('tr'); ['record_id','subject','school','G1','G2','G3','absences'].forEach(k=>tr.append(td(row[k]))); const cell=td(''),badge=document.createElement('span'); badge.className='badge'+(row.passed?'':' fail');badge.textContent=row.passed?'Passed':'Below 10';cell.append(badge);tr.append(cell);body.append(tr);});
 if(!d.rows.length){const tr=document.createElement('tr'),cell=td('No records match your selection. Try resetting the filters.');cell.colSpan=8;tr.append(cell);body.append(tr);}
 $('record-count').textContent=`${fmt(d.total)} matching records`;
 $('page-label').textContent=d.pages?`Page ${d.page} of ${d.pages}`:'No matching records';
 $('prev').disabled=d.page<=1; $('next').disabled=d.page>=d.pages;
}
function renderQuery() {
 if(!data)return;
 const query=data.queries.find(q=>q.id===$('query-select').value)||data.queries[0];
 $('query-code').textContent=query.sql;
 $('query-params').textContent='Bound parameters: '+JSON.stringify(query.parameters)+' · Read-only, executed on SQLite';
 const table=document.createElement('table'),head=document.createElement('thead'),hr=document.createElement('tr');
 query.columns.forEach(c=>hr.append(td(c.replaceAll('_',' '),'th')));head.append(hr);table.append(head);
 const body=document.createElement('tbody');query.rows.forEach(r=>{const tr=document.createElement('tr');query.columns.forEach(c=>tr.append(td(r[c])));body.append(tr);});
 if(!query.rows.length){const tr=document.createElement('tr'),cell=td('No matching results');cell.colSpan=query.columns.length;tr.append(cell);body.append(tr);}
 table.append(body);$('query-table').replaceChildren(table);
}
function renderDashboard(d,q) {
 data=d;const s=d.summary;
 count('k-records',s.records);count('k-grade',s.mean_grade,2);count('k-pass',s.pass_percent,1,'%');count('k-absence',s.mean_absences,2);
 const subjectRows=d.queries[0].rows;
 $('insight').textContent=!s.records?'No records match this selection. Reset filters to explore the full dataset.':subjectRows.length===2?
  `Portuguese: ${fmt(subjectRows.find(r=>r.subject==='Portuguese').pass_percent,1)}% passed. Mathematics: ${fmt(subjectRows.find(r=>r.subject==='Mathematics').pass_percent,1)}% passed. These are separate course populations.`:
  `${fmt(s.passed_records)} of ${fmt(s.records)} selected course records meet the pass mark. ${fmt(s.review_records)} have a final mark below 10 and more than 10 recorded absences.`;
 const grid=$('chart-grid');grid.replaceChildren();
 Object.entries(d.charts).forEach(([name,title],i)=>{const article=document.createElement('article');article.className='chart-card';const header=document.createElement('div');header.className='chart-head';const h=document.createElement('h3');h.textContent=title;const no=document.createElement('span');no.textContent=String(i+1).padStart(2,'0');header.append(h,no);const img=document.createElement('img');img.alt=title+' for the current filters';img.width=1118;img.height=598;img.src=`/api/chart/${name}.png?${q}`;img.loading=i<2?'eager':'lazy';const p=document.createElement('p');p.textContent=captions[name];img.addEventListener('error',()=>{p.textContent='Chart could not load. Reset the filters or reload to retry.';p.classList.add('error');});article.append(header,img,p);grid.append(article);});
 const selected=$('query-select').value; $('query-select').replaceChildren();d.queries.forEach(query=>{const option=document.createElement('option');option.value=query.id;option.textContent=query.title;$('query-select').append(option);});
 if(d.queries.some(x=>x.id===selected))$('query-select').value=selected;
 renderQuery();$('export').href='/api/export.csv?'+q;
}
async function refresh() {
 const current=++version; if(controller)controller.abort();controller=new AbortController();const q=params();document.body.classList.add('loading');$('status').classList.remove('error');$('status').textContent='Updating analysis…';
 try{const [dashboard,records]=await Promise.all([getJSON('/api/dashboard?'+q,controller.signal),getJSON('/api/records?'+q+'&page='+page,controller.signal)]);if(current!==version)return;renderDashboard(dashboard,q);renderRecords(records);$('status').textContent=`${fmt(dashboard.summary.records)} course records in this view · Source: UCI Student Performance`;}
 catch(e){if(e.name==='AbortError')return;$('status').textContent='Unable to update: '+e.message+'. Reset filters or reload to retry.';$('status').classList.add('error');}
 finally{if(current===version)document.body.classList.remove('loading');}
}
keys.filter(k=>k!=='search').forEach(k=>$(k).addEventListener('change',()=>{page=1;refresh();}));
let debounce;$('search').addEventListener('input',()=>{clearTimeout(debounce);debounce=setTimeout(()=>{page=1;refresh();},300);});
$('reset').addEventListener('click',()=>{clearTimeout(debounce);keys.forEach(k=>$(k).value='');page=1;refresh();});
$('prev').addEventListener('click',()=>{page=Math.max(1,page-1);refresh();});$('next').addEventListener('click',()=>{page++;refresh();});$('query-select').addEventListener('change',renderQuery);
function motion(){document.body.classList.toggle('paused',paused);$('motion').textContent=paused?'Resume animation':'Pause animation';$('motion').setAttribute('aria-pressed',String(paused));}
$('motion').addEventListener('click',()=>{paused=!paused;motion();});reduceMotion.addEventListener('change',()=>{paused=reduceMotion.matches;motion();});motion();
const links=[...document.querySelectorAll('nav a')];const observer=new IntersectionObserver(entries=>{entries.forEach(e=>{if(e.isIntersecting){links.forEach(a=>a.classList.toggle('active',a.hash==='#'+e.target.id));}});},{rootMargin:'-5% 0px -65% 0px'});document.querySelectorAll('section[id]').forEach(s=>observer.observe(s));
getJSON('/api/audit').then(a=>{let missing=0,dupes=0,flags=0;Object.values(a.subjects).forEach(s=>{missing+=s.missing_cells_before;dupes+=s.exact_duplicates_removed;flags+=s.absence_outliers_retained;});$('audit-summary').textContent=`Source audit: ${missing} missing cells, ${dupes} exact duplicates removed, ${flags} absence outliers flagged and retained.`;}).catch(()=>{$('audit-summary').textContent='See reports/preprocessing_audit.json for the full cleaning audit.';});
const canvas=$('particles'),ctx=canvas.getContext('2d');let stars=[];
function resize(){canvas.width=innerWidth;canvas.height=innerHeight;stars=Array.from({length:Math.min(45,Math.floor(innerWidth/28))},()=>({x:Math.random()*canvas.width,y:Math.random()*canvas.height,r:Math.random()*1.3+.4,s:Math.random()*.16+.04}));}addEventListener('resize',resize);resize();
let last=0;function animate(now){if(!paused&&!document.hidden&&now-last>32){ctx.clearRect(0,0,canvas.width,canvas.height);for(const p of stars){p.y-=p.s;if(p.y<0)p.y=canvas.height;ctx.fillStyle='#6b9cb7';ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,Math.PI*2);ctx.fill();}last=now;}requestAnimationFrame(animate);}requestAnimationFrame(animate);
refresh();
