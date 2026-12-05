'use strict';
const book=JSON.parse(document.getElementById('catalog').textContent);
const $=id=>document.getElementById(id);
const audio=$('audio'), status=$('status'), tracks=book.tracks, chapters=tracks.filter(t=>/^C/.test(t.id));
const key='books-player:'+book.id;
const read=()=>{try{return JSON.parse(localStorage.getItem(key))||{}}catch{return {}}};
const write=(id,time)=>{try{localStorage.setItem(key,JSON.stringify({id,time,rate:audio.playbackRate}))}catch{}};
const fmt=s=>Math.floor(s/60)+':'+String(s%60).padStart(2,'0');
const url=t=>book.source+'/pistas/'+t.id+'.mp3';
const label=t=>t.id[0]==='C'?'Capítulo '+Number(t.id.slice(1))+' · '+t.title:t.title;
const rows=new Map();
let current=null, pending=0, ready=false, last=-1, rated=1, latestLoad=0;
const remembered=read();
rated=[.75,1,1.25,1.5].includes(remembered.rate)?remembered.rate:1;
$('speed').value=String(rated);
for(const t of tracks){
 const li=document.createElement('li'),b=document.createElement('button');
 b.type='button'; b.className='row';
 for(const [cls,txt] of [['num',t.id[0]==='C'?t.id.slice(1):'↳'],['title',t.title],['time',fmt(t.duration)]]){
  const cell=document.createElement('span');cell.className=cls;cell.textContent=txt;b.append(cell);
 }
 b.addEventListener('click',()=>select(t,true));
 rows.set(t.id,b);li.append(b);$(t.id[0]==='C'?'chapters':'extras').append(li);
}
async function play(epoch){
 try{await audio.play();if(epoch===latestLoad)status.textContent='Reproduciendo.'}
 catch(e){if(epoch===latestLoad&&e.name!=='AbortError')status.textContent='Pulsa el botón de reproducción o abre el MP3 directamente.'}
}
function select(t,start=false,time=0){
 if(!t)return;
 const epoch=++latestLoad;
 ready=false;last=-1;pending=time;
 audio.pause();current=t;
 $('track-title').textContent=label(t); $('download').href=url(t);
 const i=chapters.indexOf(t);
 $('prev').disabled=i<=0; $('next').disabled=i<0||i===chapters.length-1;
 for(const [id,b] of rows){if(id===t.id)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')}
 status.textContent=time>0?'Guardado en '+fmt(Math.floor(time))+'. Pulsa reproducir para continuar.':'Pulsa reproducir para escuchar.';
 audio.src=url(t);audio.playbackRate=rated;
 if(start)play(epoch);
}
function save(){
 if(ready&&current&&!audio.ended&&Number.isFinite(audio.currentTime))write(current.id,audio.currentTime);
}
audio.addEventListener('loadedmetadata',()=>{
 if(!current||audio.currentSrc!==url(current))return;
 audio.playbackRate=rated;
 if(pending>0&&pending<audio.duration-1)audio.currentTime=pending;
 pending=0;ready=true;save();
});
audio.addEventListener('timeupdate',()=>{const t=Math.floor(audio.currentTime/5);if(t!==last){last=t;save()}});
audio.addEventListener('pause',save);
audio.addEventListener('seeked',save);
window.addEventListener('pagehide',save);
audio.addEventListener('ended',()=>{
 if(!ready||!current||audio.currentSrc!==url(current))return;
 const i=chapters.indexOf(current);
 if(i>=0&&i<chapters.length-1){write(chapters[i+1].id,0);select(chapters[i+1],true)}
 else{write(current.id,0);status.textContent=i<0?'Fin de la pista extra.':'Fin de la novela. El cuaderno es opcional.'}
});
audio.addEventListener('error',()=>{status.textContent='No se ha podido cargar el audio. Prueba abriendo el MP3 directamente.'});
$('prev').addEventListener('click',()=>select(chapters[chapters.indexOf(current)-1],true));
$('next').addEventListener('click',()=>select(chapters[chapters.indexOf(current)+1],true));
$('speed').addEventListener('change',e=>{rated=Number(e.target.value);audio.playbackRate=rated;if(ready)save()});
const initial=tracks.find(t=>t.id===remembered.id)||chapters[0];
const time=initial.id===remembered.id&&Number.isFinite(remembered.time)&&remembered.time>0&&remembered.time<initial.duration-1?remembered.time:0;
select(initial,false,time);
