/* Cuanto mejor, peor · asistente de campaña v1 · sin backend */
(()=>{'use strict';
const data=window.CMP_CAMPAIGN,root=document.getElementById('viewContainer'),KEY='cmp-campaign-checkpoints-v1';
if(!data||!root){if(root)root.textContent='No se han cargado los datos. Actualiza la página.';return;}
const ids=new Set(data.steps.map(s=>s.id)),step=id=>data.steps.find(s=>s.id===id),phase=id=>data.phases.find(p=>p.id===id),phaseSteps=id=>data.steps.filter(s=>s.phase===id);
const escape=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const num=x=>{const v=Number(x);return Number.isFinite(v)&&v>=0?Math.min(v,1e9):0};
const fmt=(x,d=0)=>Number(x).toLocaleString('es-ES',{minimumFractionDigits:d,maximumFractionDigits:d});
const initial=()=>({version:1,view:'wizard',step:'S01',checked:{},completed:{},notes:{},launchDate:'',metrics:{kindle:0,paper:0,visits:0,clicks:0,readers:0,contacts:0,expenses:0},experiments:{},theme:'light'});
function normalize(o){const n=initial();if(!o||typeof o!=='object')return n;
 if(['wizard','overview','agenda','experiments','metrics'].includes(o.view))n.view=o.view;
 if(ids.has(o.step))n.step=o.step;
 if(/^\d{4}-\d{2}-\d{2}$/.test(o.launchDate||''))n.launchDate=o.launchDate;
 if(o.theme==='dark')n.theme='dark';
 for(const s of data.steps){if(o.completed?.[s.id]===true)n.completed[s.id]=true;
 if(Array.isArray(o.checked?.[s.id]))n.checked[s.id]=o.checked[s.id].slice(0,s.checks.length).map(x=>x===true);
 if(typeof o.notes?.[s.id]==='string')n.notes[s.id]=o.notes[s.id].slice(0,8000);}
 for(const key of Object.keys(n.metrics))n.metrics[key]=num(o.metrics?.[key]);
 for(const e of data.experiments){const v=o.experiments?.[e.id];if(v&&typeof v==='object')n.experiments[e.id]={status:['pending','running','done'].includes(v.status)?v.status:'pending',evidence:typeof v.evidence==='string'?v.evidence.slice(0,8000):''};}
 return n;}
let state;try{state=normalize(JSON.parse(localStorage.getItem(KEY)));}catch{state=initial();}
function save(){try{localStorage.setItem(KEY,JSON.stringify(state));}catch{toast('No se pudo guardar. Exporta una copia.');}}
function toast(msg){const p=document.getElementById('toastRegion');if(!p)return;const d=document.createElement('div');d.className='toast';d.textContent=msg;p.appendChild(d);setTimeout(()=>d.remove(),3200);}
const doneCount=()=>data.steps.filter(s=>state.completed[s.id]).length;
const countChecked=s=>s.checks.reduce((n,_,i)=>n+Number(Boolean(state.checked[s.id]?.[i])),0);
const ready=s=>countChecked(s)===s.checks.length;
const phaseDone=p=>phaseSteps(p.id).filter(s=>state.completed[s.id]).length;
const gateIds=['S01','S02','S03','S04','S05','S06','S18','S19','S20'];
const gateRemaining=()=>gateIds.filter(id=>!state.completed[id]);
const nextPending=()=>data.steps.find(s=>!state.completed[s.id])?.id||data.steps[data.steps.length-1].id;
const status=s=>state.completed[s.id]?'done':countChecked(s)?'progress':'pending';
const dayName=off=>off===0?'Día D0':off>0?'D+'+off:'D'+off;
function dateName(off){if(!state.launchDate)return dayName(off);const [y,m,d]=state.launchDate.split('-').map(Number);return new Date(Date.UTC(y,m-1,d+off,12)).toLocaleDateString('es-ES',{day:'2-digit',month:'short',year:'numeric',timeZone:'UTC'});}
function nav(view){state.view=view;save();render();window.scrollTo({top:0,behavior:'smooth'});closeMenu();}
function openStep(id){if(!ids.has(id))return;state.step=id;nav('wizard');}
function stepMove(n){let i=data.steps.findIndex(s=>s.id===state.step);openStep(data.steps[Math.max(0,Math.min(data.steps.length-1,i+n))].id);}
const heading=(label,title,aside='')=>`<div class="section-row"><div><div class="kicker">${escape(label)}</div><h2>${escape(title)}</h2></div>${aside}</div>`;
const miniStatus=s=>`<span class="status-marker ${status(s)}">${status(s)==='done'?'Hecho':status(s)==='progress'?'En curso':'Pendiente'}</span>`;
function renderShell(){
 const done=doneCount(), pct=Math.round(done/data.steps.length*100);
 document.getElementById('heroProgressText').textContent=`${done} de ${data.steps.length} pasos`;
 document.getElementById('heroProgressFill').style.width=pct+'%';
 document.getElementById('heroProgress').setAttribute('aria-valuenow',String(pct));
 document.getElementById('statDone').innerHTML=`${done} <span>/${data.steps.length}</span>`;
 document.getElementById('statHours').textContent=fmt(data.steps.reduce((n,s)=>n+(state.completed[s.id]?0:s.hours),0),1)+' h';
 document.getElementById('statPhases').innerHTML=`${data.phases.filter(p=>phaseDone(p)===phaseSteps(p.id).length).length} <span>/${data.phases.length}</span>`;
 document.getElementById('statGate').textContent=gateRemaining().length?'No aprobado':'Apto para revisión';
 document.getElementById('sidePhaseCount').textContent=`${data.phases.filter(p=>phaseDone(p)===phaseSteps(p.id).length).length}/${data.phases.length}`;
 document.getElementById('phaseNav').innerHTML=data.phases.map(p=>`<button class="phase-link ${state.view==='wizard'&&step(state.step).phase===p.id?'active':''}" type="button" data-phase="${escape(p.id)}"><span class="phase-pin" style="background:${escape(p.color)}"></span><span>${escape(p.label)}</span><span class="phase-count">${phaseDone(p)}/${phaseSteps(p.id).length}</span></button>`).join('');
 document.querySelectorAll('.nav-choice').forEach(el=>{const active=el.dataset.view===state.view;el.classList.toggle('active',active);if(active)el.setAttribute('aria-current','page');else el.removeAttribute('aria-current');});
 document.body.classList.toggle('dark-ui',state.theme==='dark');
 document.getElementById('themeToggle').textContent=state.theme==='dark'?'☀':'◐';
}
function renderWizard(){
 const s=step(state.step),p=phase(s.phase),i=data.steps.indexOf(s),done=Boolean(state.completed[s.id]),ck=countChecked(s),all=ready(s),group=phaseSteps(s.phase);
 const resources=(s.links||[]).map(([label,key])=>data.sources[key]?`<a class="resource-link" href="${escape(data.sources[key])}" target="_blank" rel="noopener noreferrer">${escape(label)}</a>`:'').join('');
 root.innerHTML=heading(`ASISTENTE · FASE ${data.phases.indexOf(p)+1} DE ${data.phases.length}`,'Haz solo lo que toca','<button class="plain-link" data-view="agenda">Ver todos los pasos ↗</button>')+`
 <div class="wizard-layout"><article class="wizard-card">
  <div class="step-heading"><span class="step-count">PASO ${String(i+1).padStart(2,'0')} / ${data.steps.length} · ${escape(p.label)}</span>
  <div class="step-pills"><span class="mini-pill">${escape(dayName(s.offset))} · ${fmt(s.hours,1)} h</span>${s.critical?'<span class="mini-pill critical">Checkpoint crítico</span>':''}${done?'<span class="mini-pill done">✓ Completado</span>':''}</div></div>
  <h2 class="wizard-title">${escape(s.name)}</h2><p class="lead-text">${escape(s.detail)}</p>
  <div class="reason"><strong>Por qué importa.</strong> ${escape(s.why)}</div>
  ${done?'<div class="completed-banner">✓ Este paso está completado. Puedes revisarlo o desmarcarlo.</div>':''}
  <div class="check-head"><h3>Comprueba estas tres cosas</h3><span>${ck} de ${s.checks.length} verificadas</span></div>
  <div class="checks">${s.checks.map((t,j)=>{const checked=Boolean(state.checked[s.id]?.[j]);return `<label class="check-option ${checked?'checked':''}"><input type="checkbox" data-check="${escape(s.id)}" data-index="${j}" ${checked?'checked':''}><span>${escape(t)}</span></label>`}).join('')}</div>
  <div class="step-notes"><label class="input-label" for="stepNotes">Notas o incidencias <span class="sub-hint">Autoguardado · Solo en este navegador</span></label>
  <textarea class="note-area" id="stepNotes" data-notes="${escape(s.id)}" rows="3" placeholder="Ej.: Falta validar la ilustración del capítulo 7...">${escape(state.notes[s.id]||'')}</textarea></div>
  ${resources?`<div class="resources">${resources}</div>`:''}
  <div class="nav-footer"><button type="button" class="ghost-btn" data-prev ${i===0?'disabled':''}>← Anterior</button><div class="nav-controls">
  ${done?'<button class="secondary-btn" data-reopen>Marcar pendiente</button>':''}
  ${i<data.steps.length-1?'<button class="secondary-btn" data-next>Dejar pendiente y seguir →</button>':''}
  <button class="main-btn" data-complete ${all?'':'disabled'}>${done?'✓ Completado':i===data.steps.length-1?'Finalizar plan ✓':'Completar y siguiente →'}</button>
  </div></div>
  ${!all?'<p class="small-note">Completa las tres comprobaciones para cerrar este paso. Puedes seguir y dejarlo pendiente si te falta algo.</p>':''}
 </article>
 <aside class="aside-stack"><div class="aside-card">
 <div class="aside-head"><h3>${escape(p.name)}</h3><small>${phaseDone(p)}/${group.length}</small></div>
 <div class="phase-progress"><span style="width:${Math.round(phaseDone(p)/group.length*100)}%"></span></div>
 <div class="step-mini-list">${group.map(t=>`<button type="button" class="step-mini ${t.id===s.id?'active':''}" data-step="${escape(t.id)}"><span class="number">${String(data.steps.indexOf(t)+1).padStart(2,'0')}</span><span>${escape(t.name)}</span>${state.completed[t.id]?'<span class="checkmark">✓</span>':''}</button>`).join('')}</div>
 </div><div class="aside-card"><h3>Antes de publicar</h3>
 ${gateRemaining().length?`<div class="aside-alert"><span>!</span><div><strong>Publicación pendiente</strong>Quedan ${gateRemaining().length} verificaciones obligatorias.</div></div>`:'<div class="completed-banner">Los controles están marcados. Confirma la aprobación real antes de publicar.</div>'}
 <p class="small-note">El asistente no publica el libro ni controla Amazon KDP.</p><button class="plain-link side-cta" data-view="overview">Ver estado completo →</button>
 </div></aside></div>`;
}
function renderOverview(){
 const left=gateRemaining().length;
 root.innerHTML=heading('ESTADO GENERAL','Tu campaña, de un vistazo','<button class="plain-link" data-view="agenda">Abrir calendario →</button>')+`
 <div class="overview-banner"><div><strong>${left?'Todavía no estamos listos para publicar.':'Los controles de salida están marcados.'}</strong><p>${left?`Quedan ${left} checkpoints obligatorios antes de poner a la venta el libro.`:'Confirma personalmente que los archivos y la aprobación siguen siendo válidos.'}</p></div><button class="main-btn" data-open-first>Continuar mi siguiente tarea →</button></div>
 <div class="panel-grid">${data.phases.map((p,i)=>{const list=phaseSteps(p.id),d=phaseDone(p);return `
 <article class="surface phase-card"><div class="phase-card-top"><div class="phase-numeral">${String(i+1).padStart(2,'0')}</div><div><div class="kicker">${escape(p.label)}</div><h3>${escape(p.name)}</h3></div></div>
 <p>${escape(p.desc)}</p><div class="progress-line"><span style="width:${Math.round(d/list.length*100)}%"></span></div>
 <div class="phase-bottom"><small>${d} de ${list.length} pasos</small><button data-phase="${escape(p.id)}">Abrir fase →</button></div></article>`}).join('')}</div>
 ${heading('CONTROL DE SALIDA','Checkpoints imprescindibles')}
 <div class="table-shell"><table class="task-table"><thead><tr><th>PASO</th><th>CONDICIÓN</th><th>ESTADO</th></tr></thead><tbody>
 ${gateIds.map(id=>`<tr><td>${escape(id)}</td><td><button data-step="${escape(id)}">${escape(step(id).name)}</button></td><td><span class="status-marker ${state.completed[id]?'done':'blocked'}">${state.completed[id]?'Aprobado':'Pendiente'}</span></td></tr>`).join('')}
 </tbody></table></div><div style="margin-top:22px"><button class="ghost-btn" data-reset>Reiniciar todo el progreso…</button></div>`;
}
function agendaRows(query='',filter='all'){
 const rows=data.steps.filter(s=>{const match=`${s.name} ${phase(s.phase).label}`.toLocaleLowerCase('es-ES').includes(query.toLocaleLowerCase('es-ES'));
 return match&&(filter==='all'||filter==='critical'&&s.critical||filter==='done'&&state.completed[s.id]||filter==='pending'&&!state.completed[s.id]);});
 const el=document.getElementById('agendaRows');if(!el)return;
 el.innerHTML=rows.length?rows.map(s=>`<tr><td>${escape(dateName(s.offset))}</td><td><button data-step="${escape(s.id)}">${escape(s.name)}</button></td><td>${escape(phase(s.phase).label)}</td><td>${fmt(s.hours,1)} h</td><td>${miniStatus(s)}</td></tr>`).join(''):'<tr><td colspan="5"><div class="empty-state">No se han encontrado tareas.</div></td></tr>';
}
function renderAgenda(){
 root.innerHTML=heading('PLANIFICACIÓN','Calendario y tareas','<button class="plain-link" data-open-first>Volver a mi siguiente paso →</button>')+`
 <article class="surface" style="margin-bottom:20px"><div class="form-line"><label for="launchDate">Fecha objetivo de lanzamiento (D0)</label><input id="launchDate" type="date" value="${escape(state.launchDate)}"><span class="muted" style="font-size:12px">Opcional · puedes dejarla sin fijar</span></div>
 <p style="margin-top:10px">La planificación se calcula respecto a D0. No se envían notificaciones ni se sincroniza ningún calendario externo.</p></article>
 <div class="toolbar"><input id="taskSearch" type="search" placeholder="Buscar tarea…" aria-label="Buscar tareas">
 <select id="taskFilter" aria-label="Filtrar tareas"><option value="all">Todas las tareas</option><option value="pending">Solo pendientes</option><option value="critical">Solo críticas</option><option value="done">Terminadas</option></select></div>
 <div class="table-shell"><table class="task-table"><thead><tr><th>FECHA</th><th>TAREA</th><th>FASE</th><th>TIEMPO</th><th>ESTADO</th></tr></thead><tbody id="agendaRows"></tbody></table></div>`;
 agendaRows();
}
function renderExperiments(){
 root.innerHTML=heading('APRENDER DEL MERCADO','Experimentos comerciales',`<a class="plain-link" href="${escape(data.sources.experiments)}" target="_blank" rel="noopener noreferrer">Abrir metodología ↗</a>`)+
 '<div class="alert-soft">Estos tests son comprobaciones cualitativas, no sondeos estadísticos. Registra evidencias reales, sin inventar ventas ni reseñas.</div>'+
 data.experiments.map(e=>{const v=state.experiments[e.id]||{status:'pending',evidence:''};return `
 <article class="experiment-card"><div><div class="kicker">${escape(e.id)} · Objetivo: ${escape(e.goal)}</div><h3 class="experiment-title">${escape(e.title)}</h3><p class="experiment-desc">${escape(e.desc)}</p></div>
 <div class="experiment-side"><label for="status-${escape(e.id)}">ESTADO</label><select class="form-control-custom" id="status-${escape(e.id)}" data-exp-status="${escape(e.id)}">
 <option value="pending" ${v.status==='pending'?'selected':''}>Pendiente</option><option value="running" ${v.status==='running'?'selected':''}>En curso</option><option value="done" ${v.status==='done'?'selected':''}>Terminado</option></select>
 <label for="evidence-${escape(e.id)}">EVIDENCIAS / APRENDIZAJE</label><textarea class="note-area" id="evidence-${escape(e.id)}" data-exp-evidence="${escape(e.id)}" rows="3" placeholder="Qué probaste y qué aprendiste…">${escape(v.evidence)}</textarea></div></article>`;}).join('');
}
function metricResults(){
 const m=state.metrics;
 document.getElementById('metricSales').textContent=fmt(m.kindle+m.paper);
 document.getElementById('metricCtr').textContent=m.visits?fmt(m.clicks/m.visits*100,1)+' %':'—';
 document.getElementById('metricSpend').textContent=fmt(m.expenses,2)+' €';
}
function renderMetrics(){
 const m=state.metrics,fields=[['kindle','Ventas Kindle','ejemplares'],['paper','Ventas papel','ejemplares'],['readers','Lectores anticipados','personas'],['contacts','Prescriptores contactados','contactos'],['visits','Visitas medibles','visitas'],['clicks','Clics de campaña','clics'],['expenses','Gasto promocional','euros']];
 root.innerHTML=heading('DATOS COMERCIALES','Tus métricas reales','<button class="plain-link" data-export>Exportar datos ↗</button>')+
 '<div class="alert-soft">Introduce solo datos reales. Esta web no se conecta a Amazon, no rastrea visitas ni atribuye ventas a campañas automáticamente.</div>'+
 `<div class="metric-grid">${fields.map(([key,title,unit])=>`<div class="metric-tile"><label for="metric-${key}">${escape(title)} <span class="muted"> (${unit})</span></label><input id="metric-${key}" type="number" step="${key==='expenses'?'0.01':'1'}" min="0" data-metric="${key}" value="${escape(m[key])}"></div>`).join('')}</div>
 <div class="result-belt"><div><small>VENTAS REGISTRADAS</small><strong id="metricSales">—</strong><small>Kindle + tapa blanda</small></div>
 <div><small>INTERÉS POR VISITA</small><strong id="metricCtr">—</strong><small>Clics / visitas, no conversión de ventas</small></div>
 <div><small>GASTO EN PROMOCIÓN</small><strong id="metricSpend">—</strong><small>No equivale al coste de adquisición</small></div></div>`+
 heading('INTERPRETACIÓN','Qué hacemos con los datos')+
 '<div class="surface"><p>Si hay exposición y casi nadie hace clic, prueba otro gancho o creatividad. Si hay clics pero pocas compras, examina la promesa, portada, muestra y ficha. Si hay compras y críticas sobre la calidad, arregla el producto antes de promocionarlo más. No conviertas rankings de Amazon en ventas.</p></div>';
 metricResults();
}
function render(){renderShell();if(state.view==='wizard')renderWizard();else if(state.view==='overview')renderOverview();else if(state.view==='agenda')renderAgenda();else if(state.view==='experiments')renderExperiments();else renderMetrics();}
function openMenu(){document.getElementById('sidebar').classList.add('open');document.getElementById('mobileCover').classList.add('show');}
function closeMenu(){document.getElementById('sidebar').classList.remove('open');document.getElementById('mobileCover').classList.remove('show');}
function exportData(){
 const payload={product:'Cuanto mejor, peor',edition:data.edition,exportedAt:new Date().toISOString(),data:state};
 const blob=new Blob([JSON.stringify(payload,null,2)],{type:'application/json;charset=utf-8'}),url=URL.createObjectURL(blob),a=document.createElement('a');
 a.href=url;a.download='cuanto-mejor-peor-progreso-campana.json';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),2000);toast('Copia de seguridad descargada.');
}
document.addEventListener('click',ev=>{
 const b=ev.target.closest('button');if(!b)return;
 if(b.dataset.view){nav(b.dataset.view);return;}
 if(b.dataset.step){openStep(b.dataset.step);return;}
 if(b.dataset.phase){const list=phaseSteps(b.dataset.phase),s=list.find(x=>!state.completed[x.id])||list[0];if(s)openStep(s.id);return;}
 if('openFirst'in b.dataset){openStep(nextPending());return;}
 if('prev'in b.dataset){stepMove(-1);return;}
 if('next'in b.dataset){stepMove(1);toast('Paso conservado como pendiente.');return;}
 if('reopen'in b.dataset){state.completed[state.step]=false;save();render();toast('Paso marcado como pendiente.');return;}
 if('complete'in b.dataset){const s=step(state.step);if(!ready(s)){toast('Marca las tres comprobaciones.');return;}state.completed[s.id]=true;const i=data.steps.indexOf(s);if(i<data.steps.length-1)state.step=data.steps[i+1].id;save();render();window.scrollTo({top:0,behavior:'smooth'});toast('Paso completado y guardado.');return;}
 if('export'in b.dataset){exportData();return;}
 if('reset'in b.dataset){document.getElementById('resetDialog').showModal();return;}
});
document.addEventListener('change',ev=>{
 const e=ev.target;
 if(e.dataset.check){const s=step(e.dataset.check),i=Number(e.dataset.index);if(!s||!Number.isInteger(i)||i<0||i>=s.checks.length)return;const a=state.checked[s.id]||Array(s.checks.length).fill(false);a[i]=e.checked;state.checked[s.id]=a;if(!e.checked)state.completed[s.id]=false;save();render();return;}
 if(e.id==='launchDate'){state.launchDate=e.value;save();render();toast('Calendario actualizado.');return;}
 if(e.dataset.expStatus){const id=e.dataset.expStatus,v=state.experiments[id]||{status:'pending',evidence:''};v.status=e.value;state.experiments[id]=v;save();return;}
 if(e.dataset.metric){state.metrics[e.dataset.metric]=num(e.value);save();metricResults();return;}
 if(e.id==='taskFilter')agendaRows(document.getElementById('taskSearch')?.value||'',e.value);
});
document.addEventListener('input',ev=>{
 const e=ev.target;
 if(e.dataset.notes){state.notes[e.dataset.notes]=e.value;save();}
 if(e.dataset.expEvidence){const id=e.dataset.expEvidence,v=state.experiments[id]||{status:'pending',evidence:''};v.evidence=e.value;state.experiments[id]=v;save();}
 if(e.id==='taskSearch')agendaRows(e.value,document.getElementById('taskFilter')?.value||'all');
});
document.getElementById('openSidebar').addEventListener('click',openMenu);
document.getElementById('closeSidebar').addEventListener('click',closeMenu);
document.getElementById('mobileCover').addEventListener('click',closeMenu);
document.getElementById('themeToggle').addEventListener('click',()=>{state.theme=state.theme==='dark'?'light':'dark';save();render();});
document.getElementById('exportButton').addEventListener('click',exportData);
document.getElementById('importButton').addEventListener('click',()=>document.getElementById('importFile').click());
document.getElementById('importFile').addEventListener('change',async ev=>{
 const file=ev.target.files?.[0];if(!file)return;
 try{if(file.size>2e6)throw Error('Archivo demasiado grande');const o=JSON.parse(await file.text());
 if(o.product!=='Cuanto mejor, peor'||o.data?.version!==1)throw Error('No es una copia válida');
 if(!confirm('¿Reemplazar el progreso de este navegador con la copia seleccionada?'))return;
 state=normalize(o.data);save();render();toast('Progreso restaurado.');}
 catch(err){toast('Importación fallida: '+err.message);}finally{ev.target.value='';}
});
const dialog=document.getElementById('resetDialog');
document.getElementById('cancelReset').addEventListener('click',()=>dialog.close());
document.getElementById('confirmReset').addEventListener('click',()=>{state=initial();save();dialog.close();render();toast('Progreso reiniciado.');});
window.addEventListener('keydown',e=>{if(e.key==='Escape')closeMenu();});
render();
})();