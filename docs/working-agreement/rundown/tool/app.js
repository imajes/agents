'use strict';
const $ = id => document.getElementById(id);
const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];
const data = JSON.parse($('evidence').textContent);
const {cards,views,revision,ids,viewNames,flags,clone,own,fresh,reverse,fail,exists,validate,indirect,markdown,relocate,editSection,historyStep,search} = rundownModel(data);
const small = window.matchMedia('(max-width:850px)');
const h = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const number = n => String(n).padStart(2,'0');
const key = 'working-agreement:rundown:v1';
const here = () => state.layouts[state.view];
const locationOf = (id,view=state.view) => state.layouts[view].find(g=>g.ids.includes(id));
const getGroup = k => here().find(g=>g.key===k);
const counts = arr => arr.reduce((sum,x)=>sum+x.ids.length,0);
const button = (what,label,attrs='',cls='soft') => `<button class="${cls}" data-act="${what}" ${attrs}>${label}</button>`;
const choice = (value,label,selected=false) => `<option value="${h(value)}" ${selected?'selected':''}>${h(label)}</option>`;
const link = (path,label) => `<a href="${h(path)}" target="_blank" rel="noopener">${h(label)}</a>`;
const storageText = () => JSON.stringify(state);
let state=fresh(), tab='review', selectedOpen=!small.matches, previous=[];
let drag=null, over=null, timer, lastStored=null, canSave=true, conflict=false;
const undo=[],redo=[];
function showStatus(){
  $('status').classList.toggle('warn',!canSave||conflict);
  $('status').textContent=conflict?'Saving paused':!canSave?'Session only · export to keep':lastStored?'Saved in this browser':'Local draft · no changes';
  $('undo').disabled=!undo.length;
  $('redo').disabled=!redo.length;
}
function notify(text){
  clearTimeout(timer);$('toast').textContent=text;$('toast').hidden=false;
  timer=setTimeout(()=>$('toast').hidden=true,2950);
}
function blockSave(message){
  conflict=true;
  $('conflict').hidden=false;
  $('conflict').innerHTML=`<span>${h(message)}</span>${button('files','Save &amp; load')}${button('refresh','Load browser copy')}${button('overwrite','Keep this copy…')}`;
  showStatus();
}
function storeState(){
  if(conflict||!canSave){showStatus();return;}
  try{
    if(localStorage.getItem(key)!==lastStored){
      blockSave('Another copy changed. Export your work before choosing which copy to keep.');return;
    }
    const next=storageText();localStorage.setItem(key,next);lastStored=next;
  }catch{canSave=false;}
  showStatus();
}
try{
  lastStored=localStorage.getItem(key);
  if(lastStored)state=validate(JSON.parse(lastStored));
}catch{
  if(lastStored)blockSave('A previous draft could not be loaded. It has been left intact. You can export it from Save & load.');
  else canSave=false;
}
addEventListener('storage',e=>{if((e.key===key||e.key===null)&&e.newValue!==lastStored)blockSave('Another tab changed the board. Saving is paused so you can keep both drafts.');});
function commit(edit,message,opts={}){
  const snapshot=clone(state);
  edit();
  if(storageText()===JSON.stringify(snapshot))return;
  undo.push(snapshot);if(undo.length>80)undo.shift();redo.length=0;
  storeState();render(opts);
  if(message)notify(message);
}
function step(from,to,label){
  if(!from.length)return;
  state=historyStep(state,from,to);tab='review';
  storeState();render({reveal:true});notify(label);
}
function showModal(title,body,focus){
  $('dlg-title').textContent=title;$('modal').innerHTML=body;
  if(!$('dialog').open)$('dialog').showModal();
  $('dialog').scrollTop=0;
  if(focus)$(focus)?.focus();
}
function closeModal(){$('dialog').close();}
$('close-dialog').onclick=closeModal;
$('dialog').addEventListener('click',e=>{
  if(e.target!==$('dialog'))return;
  const b=$('dialog').getBoundingClientRect();
  if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)closeModal();
});
function toView(view,revealId){
  if(!own(views,view))return;
  closeModal();state.view=view;
  if(revealId&&exists(revealId))state.selected=revealId;
  else if(!locationOf(state.selected))state.selected=here().flatMap(g=>g.ids)[0]||state.selected;
  selectedOpen=!small.matches||!!revealId;tab='review';
  render({clearScroll:true,reveal:!!revealId});
}
function setPanel(open){
  selectedOpen=open;
  $('workspace').classList.toggle('closed',!open);
  $('inspector').setAttribute('aria-hidden',String(!open));
  $('inspector').inert=!open;
  $('inspector').hidden=!open;
  const modalCard=small.matches&&open;
  document.querySelector('.appbar').inert=modalCard;
  document.querySelector('.canvas').inert=modalCard;
  if(!open&&small.matches)document.querySelector('.card.selected')?.focus({preventScroll:true});
}
function select(id,panel='review',push=true){
  if(!exists(id))return;
  if(push&&id!==state.selected){previous.push(state.selected);if(previous.length>60)previous.shift();}
  state.selected=id;tab=panel;
  setPanel(true);
  $$('.card').forEach(c=>{const yes=c.dataset.card===id;c.classList.toggle('selected',yes);c.setAttribute('aria-pressed',String(yes));});
  renderDetail();reveal(id);
  if(small.matches)$('inspector').querySelector('[data-act="close-card"]').focus({preventScroll:true});
}
function reveal(id){
  requestAnimationFrame(()=>{
    const card=document.querySelector(`.card[data-card="${id}"]`);
    if(card)card.scrollIntoView({block:'nearest',inline:'nearest',behavior:'instant'});
  });
}
function jumpGroup(group){
  const lane=$$('section.lane').find(x=>x.dataset.lane===group);
  if(lane)$('lanes').scrollLeft=lane.offsetLeft-$('lanes').offsetLeft-parseInt(getComputedStyle($('lanes')).paddingLeft,10);
}
function flagHTML(id){
  const flag=state.flags[id];
  return `${flag?`<span class="cardmark ${flag}">${flags[flag]}</span>`:''}${state.notes[id]?.trim()?'<span class="cardmark later">Note</span>':''}`;
}
function renderCard(id){
  const c=cards[id],active=id===state.selected,mark=flagHTML(id);
  return `<button class="card ${active?'selected':''}" draggable="true" data-card="${id}" aria-pressed="${active}" aria-label="${id} · ${h(c.title)}">
    <span class="cardtop"><span class="code">${id}</span><span class="origin">${h(c.origin)}</span><span class="spacer"></span><span aria-hidden="true" class="handle"></span></span>
    <span class="card-title">${h(c.title)}</span>${mark?`<span class="minibar">${mark}</span>`:''}</button>`;
}
function renderBoard({clearScroll=false,reveal:revealItem=false}={}){
  const lanes=$('lanes');
  const scroll=clearScroll?{}:Object.fromEntries($$('.pile').map(x=>[x.dataset.group,x.scrollTop]));
  const x=clearScroll?0:lanes.scrollLeft;
  $('views').innerHTML=Object.entries(viewNames).map(([view,label])=>`<button data-act="view" data-view="${view}" class="${view===state.view?'active':''}" aria-pressed="${view===state.view}">${label}</button>`).join('');
  $('heading').textContent=views[state.view].name;
  $('lead').textContent=views[state.view].lead;
  $('stats').textContent=counts(here())+' cards · '+here().length+' sections';
  $('browse').textContent='Find all '+ids.length+' cards';
  lanes.classList.toggle('wide',here().length>3);
  lanes.innerHTML=here().map((g,n)=>`<section class="lane" data-lane="${g.key}" data-tone="${n%5}" aria-label="${h(g.title)}">
    <div class="lane-head"><span class="serial">${number(n+1)}</span><span class="count">${g.ids.length} ${g.ids.length===1?'card':'cards'}</span><span class="spacer"></span>${button('editgroup','···',`data-group="${g.key}" aria-label="Edit section ${h(g.title)}" title="Rename or move section"`,'quiet more')}</div>
    <h3>${h(g.title)}</h3><p class="tip">${h(g.tip)}</p>
    <div class="pile" data-group="${g.key}">${g.ids.map(renderCard).join('')}</div>
    ${button('library','＋ Add or move a card',`data-group="${g.key}" aria-label="Add or move a card to ${h(g.title)}"`,'add')}</section>`).join('');
  $$('.pile').forEach(p=>p.scrollTop=scroll[p.dataset.group]||0);
  lanes.scrollLeft=x;requestAnimationFrame(setArrows);
  if(revealItem)reveal(state.selected);
}
function setArrows(){
  const l=$('lanes'), scroll=l.scrollWidth>l.clientWidth+2;
  $('left').hidden=$('right').hidden=!scroll;
  $('left').disabled=l.scrollLeft<=2;$('right').disabled=l.scrollLeft+l.clientWidth>=l.scrollWidth-2;
}
function pan(direction){
  const lane=document.querySelector('.lane');if(lane)$('lanes').scrollBy({left:direction*(lane.offsetWidth+parseInt(getComputedStyle($('lanes')).gap)),behavior:'smooth'});
}
$('lanes').addEventListener('scroll',setArrows);
$('left').onclick=()=>pan(-1);$('right').onclick=()=>pan(1);
new ResizeObserver(setArrows).observe($('lanes'));
small.addEventListener('change',()=>{setPanel(!small.matches);if(!small.matches)renderDetail();});
function render(opts={}){
  setPanel(selectedOpen);renderBoard(opts);renderDetail();showStatus();
}
function related(list){
  return list.length?`<div class="refs">${list.map(k=>button('ref',`<span class="code">${k}</span> <span>${h(cards[k].title)}</span>`,`data-id="${k}"`,'ref')).join('')}</div>`:'<p class="small">No link recorded.</p>';
}
function place(id,view){
  const g=locationOf(id,view);
  return g?button('showgroup',h(g.title),`data-view="${view}" data-id="${id}"`,'link'):'No group yet';
}
function detailsHTML(c){
  const id=c.id;
  if(tab==='trace'){
    const more=indirect(id);
    return `<p class="small">These are proposed relationships. A changed input calls for a check of what relied on it.</p>
      <section class="section"><h3>Builds on · ${c.needs.length}</h3>${related(c.needs)}</section>
      <section class="section"><h3>Directly informs · ${reverse[id].length}</h3>${related(reverse[id])}</section>
      ${more.length?`<details><summary>Further connections · ${more.length}</summary>${related(more)}</details>`:''}
      <div class="linkrow">${link('../lineage.md','See a worked correction ↗')}</div>`;
  }
  if(tab==='notes')return `<section class="section"><h3>${h(c.prompt)}</h3><p class="hint">Capture your view, a counterexample or a source to check. Notes stay with this card in every view.</p>
    <label for="note" class="field">Review notes</label><textarea id="note" class="note" maxlength="20000" placeholder="What matters here? What would change your mind?">${h(state.notes[id])}</textarea>
    <p class="small">Export a snapshot to bring notes into a later discussion. A note or flag never changes the agreement.</p></section>`;
  const extra=id.startsWith('EV')?button('exercise','Try the source example','','link'):state.view==='skills'?link('skills.md','Skill review ↗'):'';
  return `<section class="section"><div class="kicker">What it helps with</div><p>${h(c.forIt)}</p></section>
    <section class="section"><div class="kicker cost">Tradeoff to examine</div><p>${h(c.against)}</p></section>
    <figure class="quote"><blockquote>“${h(c.quote)}”</blockquote><figcaption>${link(c.source,c.label+' ↗')}</figcaption></figure>
    <div class="linkrow">${link(c.path,'Card file ↗')}${link(c.topic,'Discussion '+c.question+' ↗')}${extra}</div>
    <div class="placement"><div><p>Possible home · ${place(id,'homes')}</p><p>Review group · ${place(id,'skills')}</p><p>Story · ${place(id,'story')}</p></div></div>
    <div class="section"><p class="hint">${h(c.prompt)}</p></div>`;
}
function renderDetail(){
  const c=cards[state.selected];
  $('previous').disabled=!previous.length;
  $('cardheading').innerHTML=`<div class="meta"><span class="code">${c.id}</span>${h(c.part)}</div><h2>${h(c.title)}</h2>`;
  $$('[data-panel]').forEach(b=>{b.classList.toggle('active',b.dataset.panel===tab);b.setAttribute('aria-pressed',String(b.dataset.panel===tab));});
  $('note-dot').classList.toggle('on',!!state.notes[c.id]?.trim());
  $('details').innerHTML=detailsHTML(c);$('details').scrollTop=0;
  const included=!!locationOf(c.id);
  $('cardactions').innerHTML=`<div class="card-actions"><select id="flag" aria-label="Flag card for review">${Object.entries(flags).map(([k,v])=>choice(k,v,(state.flags[c.id]||'')===k)).join('')}</select>${button('move',included?'Move card…':'Add to view…',`data-id="${c.id}"`,'primary')}</div>
    ${state.view!=='table'&&!locationOf(c.id,'table')?`<button data-act="pin" data-id="${c.id}" class="text" style="margin-top:9px">＋ Add to the opening rundown</button>`:''}`;
  $('flag').onchange=e=>{const flag=e.target.value;commit(()=>{if(flag)state.flags[c.id]=flag;else delete state.flags[c.id];},flag?'Flagged for '+flags[flag].toLowerCase():'Flag cleared');};
  if($('note')){
    let edited=false;
    $('note').oninput=e=>{
      if(!edited){undo.push(clone(state));if(undo.length>80)undo.shift();redo.length=0;edited=true;}
      const val=e.target.value;
      if(val)state.notes[c.id]=val;else delete state.notes[c.id];
      $('note-dot').classList.toggle('on',!!val.trim());storeState();
    };
    $('note').onblur=()=>{
      edited=false;
      const el=document.querySelector('.card[data-card="'+c.id+'"]');
      if(el){
        el.querySelector('.minibar')?.remove();
        if(flagHTML(c.id))el.insertAdjacentHTML('beforeend','<span class="minibar">'+flagHTML(c.id)+'</span>');
      }
    };
  }
}


function move(id,key,before='',view=state.view){
  const target=state.layouts[view].find(g=>g.key===key);if(!target||!exists(id)||before===id)return;
  commit(()=>relocate(state,id,key,before,view),id+' · '+target.title,{reveal:view===state.view});
}
function movement(id,view=state.view){
  const old=locationOf(id,view),groups=state.layouts[view],pin=view!==state.view;
  const allowRemove=old&&['table','skills'].includes(view);
  showModal(pin?'Add to the rundown':old?'Move card':'Add card to this view',`<p><b>${id} · ${h(cards[id].title)}</b></p>
    <label class="field" for="target">Section</label>
    <select id="target">${groups.map(g=>choice(g.key,g.title,g===old)).join('')}</select>
    <label class="field" for="position">Position</label><select id="position"></select>
    <div class="row"><button id="confirm-move" class="primary">${old?'Move here':'Add here'}</button>
    ${allowRemove?'<button id="take-out" class="quiet">Take out of this view</button>':''}</div>
    <p class="hint">Only this arrangement changes. Every card stays in the library.</p>`,'target');
  const positions=()=>{
    const group=groups.find(g=>g.key===$('target').value),arr=group.ids.filter(i=>i!==id);
    $('position').innerHTML=arr.map((k,n)=>choice(k,(n+1)+' · Before '+cards[k].title)).join('')+choice('',arr.length?'End of section':'First card',true);
  };
  positions();
  $('target').onchange=positions;
  $('confirm-move').onclick=()=>{const to=$('target').value,before=$('position').value;closeModal();move(id,to,before,view);if(small.matches&&!pin)setPanel(false);};
  if($('take-out'))$('take-out').onclick=()=>{
    closeModal();commit(()=>{old.ids=old.ids.filter(i=>i!==id);},'Removed from this view · still in the library');
    if(small.matches)setPanel(false);
  };
}
function groupForm(key){
  const group=getGroup(key),index=group?here().indexOf(group):here().length;
  showModal(group?'Edit this section':'New section',`<label class="field" for="section-title">Section name</label>
      <input id="section-title" maxlength="140" value="${h(group?.title)}" placeholder="A question to explore">
      <label class="field" for="section-tip">What belongs here?</label>
      <textarea id="section-tip" rows="3" maxlength="1200">${h(group?.tip)}</textarea>
      <label class="field" for="section-position">Section position</label>
      <select id="section-position">${here().filter(g=>g!==group).map((g,n)=>choice(n,(n+1)+' · Before '+g.title,index===n)).join('')}${choice('end','Last section',index===here().length-(group?1:0))}</select>
      <div class="row"><button id="confirm-group" class="primary">${group?'Save section':'Add section'}</button>${group&&!group.ids.length&&here().length>1?'<button id="remove-group" class="quiet">Remove empty section</button>':''}</div>
      <div id="group-error" class="error" role="alert"></div><p class="hint">A section name, its description and its position belong only to this view.</p>`,'section-title');
  $('confirm-group').onclick=()=>{
    const title=$('section-title').value.trim(),tip=$('section-tip').value.trim(),position=$('section-position').value;
    if(!title){$('group-error').textContent='Give this section a name.';return;}
    if(!group&&here().length>=200){$('group-error').textContent='This view already has 200 sections.';return;}
    if(here().some(g=>g!==group&&g.title.toLowerCase()===title.toLowerCase())){$('group-error').textContent='Please choose a different name from the other sections.';return;}
    const next=group||{ids:[],key:'g'+Date.now().toString(36)};
    closeModal();commit(()=>{
      editSection(state,next.key,title,tip,position);
    },group?'Section updated':'Section added');
    jumpGroup(next.key);
  };
  if($('remove-group'))$('remove-group').onclick=()=>{closeModal();commit(()=>here().splice(index,1),'Empty section removed');};
}
function sections(focusKey='',movement=''){
  const scroll=focusKey?$('dialog').scrollTop:0;
  const list=here().map((g,n)=>{
    const action=(what,glyph,label,disabled=false)=>button(what,glyph,`data-group="${g.key}" title="${label}" aria-label="${label} · ${h(g.title)}" ${disabled?'disabled':''}`,'soft');
    return `<div class="item outline-row">
      ${button('jump',`<span class="code">${number(n+1)}</span><span><strong>${h(g.title)} · ${g.ids.length}</strong><span class="outline-note">${h(g.tip)}</span></span>`,`data-group="${g.key}"`,'quiet')}
      <div class="outline-actions">${action('earlier','↑','Move earlier',n===0)}${action('later','↓','Move later',n===here().length-1)}${action('editgroup','Edit','Edit section')}</div>
    </div>`;
  }).join('');
  showModal(viewNames[state.view]+' · sections',`<p class="hint">Read the sequence, move a whole section with its cards, or select a title to jump there. Only this view changes.</p>${list}<div class="row">${button('addgroup','＋ New section','','primary')}</div>`);
  if(focusKey){
    const choices=$$('.outline-actions button').filter(b=>b.dataset.group===focusKey&&!b.disabled);
    const next=choices.find(b=>b.dataset.act===movement)||choices[0];
    $('dialog').scrollTop=scroll;
    next?.focus({preventScroll:true});
    next?.closest('.item').scrollIntoView({block:'nearest',inline:'nearest'});
  }
}
function shiftSection(key,action){
  const g=getGroup(key),i=here().indexOf(g),dest=i+(action==='earlier'?-1:1);
  if(!g||dest<0||dest>=here().length)return;
  commit(()=>editSection(state,key,g.title,g.tip,dest));
  sections(key,action);
}
function library(key=''){
  const target=getGroup(key),label=target?'Choose for '+target.title:'All '+ids.length+' cards';
  showModal(label,`<input aria-label="Find cards" id="query" type="search" autocomplete="off" placeholder="Search a claim, source, ID or your notes">
    <div class="minirow"><select id="selectpart" aria-label="Area"><option value="">All areas</option>${[...new Set(ids.map(id=>cards[id].part))].sort().map(s=>choice(s,s)).join('')}</select>
    <select id="selectflag" aria-label="Review flag"><option value="">All flags</option><option value="notes">With notes</option>${Object.entries(flags).filter(([k])=>k).map(([k,v])=>choice(k,v)).join('')}</select></div>
    <p id="hitcount" role="status"></p><div id="hits"></div>
    <p class="hint">${target?'Selecting the title opens its evidence. Add and Move change this view only.':'Inspect a card first or add it to your arrangement. A card appears at most once per view.'}</p>`,'query');
  const filter=()=>{
    const query=$('query').value.trim().toLowerCase(),part=$('selectpart').value,flag=$('selectflag').value;
    const found=search(state,query,part,flag);
    $('hitcount').textContent=found.length+' matching '+(found.length===1?'card':'cards');
    $('hits').innerHTML=found.map(id=>{
      const c=cards[id],g=locationOf(id);
      const add=target?g===target?'Here':g?'Move':'Add':g?'Show':'Add…';
      return `<div class="item">${button('ref',`<span class="code">${id}</span><span><strong>${h(c.title)}</strong><br><span class="small">${h(c.part)} · ${h(c.origin)}${state.flags[id]?' · '+flags[state.flags[id]]:''}</span></span>`,`data-id="${id}"`,'quiet')}
      ${button(target?'addto':g?'ref':'move',add,`data-group="${h(key)}" data-id="${id}" ${target&&target===g?'disabled':''}`)}</div>`;
    }).join('')||'<p class="hint">Try a shorter term, another source or a different flag.</p>';
    $('hits').scrollTop=0;
  };
  $('query').oninput=filter;$('selectflag').onchange=filter;$('selectpart').onchange=filter;filter();
  $('query').onkeydown=e=>{if(e.key==='Enter')$('hits').querySelector('button')?.click();};
}
function dragClear(){
  $$('.insert,.at-end,.drop,.dragging').forEach(el=>el.classList.remove('insert','at-end','drop','dragging'));drag=null;over=null;
}
$('lanes').addEventListener('dragstart',e=>{
  const el=e.target.closest('[data-card]');if(!el)return;
  drag=el.dataset.card;e.dataTransfer.effectAllowed='move';e.dataTransfer.setData('text/plain',drag);
  el.classList.add('dragging');
});
$('lanes').addEventListener('dragover',e=>{
  if(!drag)return;
  const lane=e.target.closest('[data-lane]');if(!lane)return;
  e.preventDefault();e.dataTransfer.dropEffect='move';
  const pile=lane.querySelector('.pile'),bd=pile.getBoundingClientRect(),box=$('lanes').getBoundingClientRect();
  if(e.clientX<box.left+27)$('lanes').scrollLeft-=17;
  if(e.clientX>box.right-27)$('lanes').scrollLeft+=17;
  if(e.clientY<bd.top+26)pile.scrollTop-=14;
  if(e.clientY>bd.bottom-26)pile.scrollTop+=14;
  const el=$$('.card',pile).find(c=>{if(c.dataset.card===drag)return false;const r=c.getBoundingClientRect();return r.top+r.height/2>e.clientY;});
  const before=el?.dataset.card||'';
  if(over?.key===lane.dataset.lane&&over.before===before)return;
  $$('.insert,.at-end,.drop').forEach(c=>c.classList.remove('insert','at-end','drop'));
  lane.classList.add('drop');if(el)el.classList.add('insert');else pile.classList.add('at-end');
  over={key:lane.dataset.lane,before};
});
$('lanes').addEventListener('drop',e=>{
  if(!drag||!over||e.target.closest('[data-lane]')?.dataset.lane!==over.key){dragClear();return;}
  e.preventDefault();const id=drag,{key,before}=over;dragClear();move(id,key,before);
});
document.addEventListener('dragend',dragClear);
function read(){
  const list=here().map((g,i)=>`<h3>${number(i+1)} · ${h(g.title)}</h3><p class="hint">${h(g.tip)}</p>${g.ids.map(k=>`<div class="item">${button('ref',`<span class="code">${k}</span><strong>${h(cards[k].title)}</strong>`,`data-id="${k}"`,'quiet')}${flagHTML(k)}</div>${state.notes[k]?`<div class="history-note">${h(state.notes[k])}</div>`:''}`).join('')}`).join('');
  showModal(viewNames[state.view]+' · reading order',`<p>A preview of this arrangement. The underlying card files and the working agreement are unchanged.</p><div class="row">${button('markdown','Export reading order','','primary')}${link('orders/'+state.view+'.md','Original order ↗')}</div>${list}`);
}
function download(text,ext){
  const url=URL.createObjectURL(new Blob([text],{type:ext==='json'?'application/json':'text/markdown;charset=utf-8'}));
  const a=document.createElement('a');a.href=url;
  a.download='rundown-'+state.view+'-'+new Date().toISOString().replace(/[:.]/g,'-')+'.'+ext;
  document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),30000);
}
function files(){
  showModal('Save & load',`<p><b>${canSave&&!conflict?'Edits stay in this browser on this device.':'Browser saving is unavailable or paused.'}</b> Export a JSON snapshot to keep all arrangements, notes and flags together. For discussion, the reading order is a plain Markdown file.</p>
    <div class="row">${button('export','Export snapshot','','primary')}${button('markdown','Export reading order')}${conflict&&lastStored?button('oldcopy','Export prior browser copy'):''}</div>
    <h3>Bring a draft back</h3><p class="hint">Choose an exported JSON file. You will see a summary before loading. Your current draft stays intact until you choose to replace it.</p>
    <input id="import" type="file" accept=".json,application/json" aria-label="Choose a snapshot">
    <div id="import-result" aria-live="polite"></div>
    <details><summary>Copy the snapshot as text</summary><p class="hint">Useful if this preview blocks file downloads.</p><textarea id="raw" rows="5" readonly aria-label="Snapshot text"></textarea><div class="row">${button('selecttext','Select all text')}</div></details>
    <p class="hint">Revision ${revision} · ${ids.length} cards. There is no shared server or automatic synchronization. Notes may contain private material.</p>`);
  $('raw').value=JSON.stringify(state,null,2);
  $('import').onchange=async e=>{
    const file=e.target.files[0],out=$('import-result');out.className='';out.textContent='';if(!file)return;
    try{
      fail(file.size<=20000000,'That file is larger than a Rundown snapshot.');
      const next=validate(JSON.parse(await file.text()));
      if(!out.isConnected||file!==e.target.files[0])return;
      out.innerHTML=`<p class="hint">${h(file.name)} · ${Object.keys(next.notes).length} notes · ${Object.keys(next.flags).length} flags · ${counts(next.layouts.table)} opening cards. Replaces your current draft. Undo can restore it in this session.</p><div class="row"><button id="accept-import" class="primary">Load this draft</button></div>`;
      $('accept-import').onclick=()=>{closeModal();tab='review';previous=[];selectedOpen=!small.matches;commit(()=>{state=next;},'Draft loaded',{clearScroll:true,reveal:true});};
    }catch(err){if(!out.isConnected||file!==e.target.files[0])return;out.className='error';out.textContent=err instanceof SyntaxError?'This file is not valid JSON. Your draft is unchanged.':err.message;}
  };
}


function exercise(){
  const {claim,sources,cases}=data.exercise;
  const names=['Reddit report','Preprint','Reviewed paper','Classroom principle'];
  showModal('How strong is the claim?',`<p class="small">Fictional example · the same editor build</p><p><strong>“${h(claim)}”</strong></p>
    <div class="case-tabs" role="group" aria-label="Source to examine">${names.map((label,i)=>button('sourcecase',label,`data-source="${i}"`)).join('')}</div>
    <div class="case-panel" id="case-source" aria-live="polite"></div>
    <h3>Change one observation</h3>
    <p class="hint">The preprint and the reviewed paper use the same 20 runs. A log corrects one of the control results.</p>
    <div class="case-tabs" role="group" aria-label="Version of the test results">${cases.map(([label],i)=>button('resultcase',h(label),`data-result="${i}"`)).join('')}</div>
    <div class="case-panel" id="case-result" aria-live="polite"></div>
    <p class="hint">Which judgment moved, and which held up? An observed success rate and confidence in a causal claim answer different questions.</p>
    <div class="linkrow">${button('ref','EV25 · Near-identical scores','data-id="EV25"','link')}${button('ref','EV14 · Changed premises','data-id="EV14"','link')}${link('critical-reading.md','Read the exercise ↗')}</div>`);
  function pick(kind,index){
    const isSource=kind==='source';
    const [basis,first,second]=isSource?sources[index]:cases[index].slice(1);
    const labels=isSource?['What it supports','Limit on the conclusion']:['Does it help?','Is it necessary?'];
    $$('.case-tabs [data-'+kind+']').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset[kind])===index)));
    $('case-'+kind).innerHTML=`<p>${h(basis)}</p><p><b>${labels[0]}</b> ${h(first)}</p><p><b>${labels[1]}</b> ${h(second)}</p>`;
  }
  for(const key of ['source','result']){
    $$('.case-tabs [data-'+key+']').forEach(b=>b.onclick=()=>pick(key,Number(b.dataset[key])));
    pick(key,0);
  }
}
function help(){
  showModal('How to use the rundown',`<p>Start with one card. Its review shows the benefit, the objection and the source. Connections show which ideas it builds on and what might need another look if it changes.</p>
  <h3>Five ways to arrange the same files</h3><ol>${Object.entries(viewNames).map(([v,label])=>`<li><b>${label}.</b> ${h(views[v].lead)}</li>`).join('')}</ol>
  <h3>Try a different order</h3><p>Drag a card, or select it and choose <b>Move card</b>. The section menu changes its name, description or position. Use <b>Sections</b> to read the outline and rearrange whole sections with their cards. The library finds any card, even outside the current view.</p>
  <h3>Keep a discussion</h3><p>Flag a card or write a note. Both follow it across views. The notes and arrangement are private to this browser until you export them. A card move, note or flag changes no guide, skill or approval.</p>
  <p><b>Shortcuts</b> &nbsp; / finds cards. Escape closes an overlay. ⌘Z or Ctrl+Z undoes an edit. Shift adds redo. Use Tab and Enter for all card and section moves.</p>
  <div class="linkrow">${link('README.md','Reading guide ↗')}${link('skills.md','Skill assessment ↗')}${link('../record.md','Decision history ↗')}${link('critical-reading.md','Critical reading ↗')}</div>
  <details><summary>Sources and credits</summary><p class="hint">Card source passages retain the original wording with display markup simplified. Source links lead to the local records used to build this copy. Connections and possible homes are suggestions for review.</p><p class="hint">Karla · SIL Open Font License. Font Awesome Pro Plus 7.3.1 · Duotone Light table-columns and diagram-project. License files and provenance sit beside the board source.</p><pre style="white-space:pre-wrap;font-size:11px" id="ofl"></pre></details>`);
  $('ofl').textContent=$('font-license').content.textContent;
}
function restore(){
  const view=state.view;
  showModal('Restore this view?',`<p>Put <b>${viewNames[view]}</b> back in its original order. Your notes, flags and other views stay as they are. You can undo this in this session.</p><div class="row"><button id="confirm-reset" class="primary">Restore view</button>${button('dismiss','Cancel')}</div>`);
  $('confirm-reset').onclick=()=>{closeModal();commit(()=>{state.layouts[view]=clone(views[view].groups);if(!locationOf(state.selected))state.selected=here()[0].ids[0];},'View restored',{clearScroll:true});};
}
function resolveConflict(useNew){
  showModal(useNew?'Keep this copy?':'Load the browser copy?',`<p>${useNew?'This will replace the version saved in the browser with the draft on this screen.':'This will replace the draft on this screen with the saved browser copy.'} Export any changes you need before continuing.</p><div id="conflict-message" class="error"></div><div class="row"><button id="confirm-copy" class="primary">${useNew?'Keep this copy':'Load browser copy'}</button>${button('dismiss','Cancel')}</div>`);
  $('confirm-copy').onclick=()=>{
    try{
      const latest=localStorage.getItem(key);
      if(!useNew){const next=latest?validate(JSON.parse(latest)):fresh();undo.push(clone(state));redo.length=0;state=next;}
      lastStored=latest;conflict=false;canSave=true;$('conflict').hidden=true;closeModal();storeState();render({reveal:true});
    }catch{$('conflict-message').textContent='That draft cannot be loaded here. Your changes are still on screen.';}
  };
}
document.addEventListener('click',event=>{
  const target=event.target.closest('button');
  if(!target){
    if(small.matches && event.target===$('workspace'))setPanel(false);
    return;
  }
  const {card,act,group,id,view,panel}=target.dataset;
  if(card){select(card);return;}
  if(panel){tab=panel;renderDetail();if(tab==='notes')$('note').focus();return;}
  switch(act){
    case 'view':toView(view);break;
    case 'showgroup':toView(view,id);if(small.matches)setPanel(false);break;
    case 'ref':closeModal();select(id);break;
    case 'previous':if(previous.length)select(previous.pop(),'review',false);break;
    case 'close-card':setPanel(false);break;
    case 'library':library(group);break;
    case 'move':movement(id);break;
    case 'pin':movement(id,'table');break;
    case 'addto':closeModal();move(id,group);break;
    case 'editgroup':groupForm(group);break;
    case 'addgroup':groupForm();break;
    case 'exercise':exercise();break;
    case 'sections':sections();break;
    case 'earlier':case 'later':shiftSection(group,act);break;
    case 'jump':closeModal();jumpGroup(group);break;
    case 'dismiss':closeModal();break;
    case 'files':files();break;
    case 'export':download(JSON.stringify(state,null,2),'json');break;
    case 'oldcopy':download(lastStored,'json');break;
    case 'selecttext':$('raw').select();break;
    case 'markdown':download(markdown(state),'md');break;
    case 'overwrite':resolveConflict(true);break;
    case 'refresh':resolveConflict(false);break;
  }
});
$('undo').onclick=()=>step(undo,redo,'Change undone');
$('redo').onclick=()=>step(redo,undo,'Change reapplied');
$('files').onclick=files;$('read').onclick=read;$('reset').onclick=restore;$('help').onclick=help;
document.addEventListener('keydown',e=>{
  if(e.defaultPrevented||e.isComposing||$('dialog').open)return;
  if(e.key==='Escape'&&selectedOpen){setPanel(false);return;}
  if(e.target.matches('input,textarea,select,[contenteditable]'))return;
  if(e.key==='/'&&!e.ctrlKey&&!e.metaKey&&!e.altKey){e.preventDefault();library();}
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='z'){e.preventDefault();if(e.shiftKey)$('redo').click();else $('undo').click();}
});
function goHash(){
  const hash=location.hash.slice(1);
  if(exists(hash)){select(hash);return;}
  if(own(views,hash))toView(hash);
}
render();goHash();
addEventListener('hashchange',goHash);
