'use strict';
// Pure operations shared by the offline board and its checks.
function rundownModel(data){
const {cards, views, revision} = data;
const ids = Object.keys(cards);
const viewNames = {table:'Rundown',story:'Narrative',needs:'Needs',homes:'Placement',skills:'Skills'};
const flags = {'':'No flag',discuss:'Discuss',question:'Question',later:'Revisit'};
const clone = x => JSON.parse(JSON.stringify(x));
const own = (o,k) => Object.prototype.hasOwnProperty.call(o,k);
const fresh = () => ({format:'agreement-rundown/1',revision,layouts:Object.fromEntries(Object.entries(views).map(([k,v])=>[k,clone(v.groups)])),notes:{},flags:{},view:'table',selected:'AT11'});
const reverse = Object.fromEntries(ids.map(k=>[k,ids.filter(t=>cards[t].needs.includes(k))]));
const fail = (ok,msg) => {if(!ok) throw new Error(msg);};
const exists = k => typeof k === 'string' && own(cards,k);
const str = (v,n) => typeof v==='string' && v.length<=n;
const validate = raw => {
  fail(raw && raw.format==='agreement-rundown/1' && raw.layouts,'Choose a Rundown JSON file exported from this board.');
  fail(raw.revision===revision,'This file belongs to a different card revision. Keep the original export and compare versions before merging.');
  const dict=v=>v!==null&&typeof v==='object'&&!Array.isArray(v);
  fail(dict(raw.layouts)&&dict(raw.notes)&&dict(raw.flags),'Missing or malformed layouts, flags or notes.');
  fail(typeof raw.view==='string'&&own(views,raw.view)&&exists(raw.selected),'Invalid view or selected card.');
  const d=fresh();
  for(const name of Object.keys(views)){
    const layout=raw.layouts[name], seen=new Set(), seenGroups=new Set();
    fail(Array.isArray(layout)&&layout.length>0&&layout.length<=200,'Invalid section list.');
    d.layouts[name]=layout.map(g=>{
      fail(g && str(g.key,60)&&/^[a-zA-Z0-9_-]+$/.test(g.key)&&!seenGroups.has(g.key),'Duplicate or malformed section.');
      seenGroups.add(g.key);
      fail(str(g.title,140)&&g.title.trim()&&str(g.tip,1200)&&Array.isArray(g.ids),'Missing section text or cards.');
      for(const id of g.ids){
        fail(exists(id)&&!seen.has(id),'Unknown or repeated card in a view.');
        seen.add(id);
      }
      return {key:g.key,title:g.title,tip:g.tip,ids:[...g.ids]};
    });
    if(['story','needs','homes'].includes(name))fail(seen.size===ids.length,'A complete view is missing a card.');
  }
  for(const [id,n] of Object.entries(raw.notes||{})){
    fail(exists(id)&&str(n,20000),'A note is malformed or too long.');
    d.notes[id]=n;
  }
  for(const [id,f] of Object.entries(raw.flags||{})){
    fail(exists(id)&&typeof f==='string'&&own(flags,f),'Invalid review flag.');
    d.flags[id]=f;
  }
  d.view=raw.view;
  d.selected=raw.selected;
  return d;
};
function indirect(id){
  const seen=new Set([id,...reverse[id]]),walk=[...reverse[id]],extra=[];
  for(let j=0;j<walk.length;j++)for(const k of reverse[walk[j]])if(!seen.has(k)){seen.add(k);walk.push(k);extra.push(k);}
  return extra;
}
function markdown(state){
  const text=['# '+viewNames[state.view]+' · review draft','','Board revision '+revision+'. This arrangement carries no approval.'];
  state.layouts[state.view].forEach(g=>{
    text.push('','## '+g.title,'',g.tip,'');
    g.ids.forEach(id=>{
      const c=cards[id];
      text.push('### '+id+' · '+c.title+(state.flags[id]?' · '+flags[state.flags[id]]:''),'',c.forIt,'',c.against,'','Source · '+c.label,'','> '+c.quote,'');
      text.push('Discussion '+c.question+' · '+c.prompt,'');
      if(c.needs.length)text.push('Builds on '+c.needs.join(', '),'');
      if(state.notes[id])text.push('Review note','','> '+state.notes[id].split('\n').join('\n> '),'');
    });
  });
  return text.join('\n');
}

function relocate(state,id,key,before='',view=state.view){
  fail(exists(id)&&own(views,view),'Unknown card or view.');
  const groups=state.layouts[view],target=groups.find(g=>g.key===key);
  fail(target,'Missing target section.');
  if(id===before)return;
  if(before)fail(target.ids.includes(before),'The insertion point moved.');
  const old=groups.find(g=>g.ids.includes(id));
  if(old)old.ids.splice(old.ids.indexOf(id),1);
  target.ids.splice(before?target.ids.indexOf(before):target.ids.length,0,id);
  state.selected=id;
}
function editSection(state,key,title,tip,position){
  const layout=state.layouts[state.view],index=layout.findIndex(g=>g.key===key);
  const group=index<0?{ids:[],key}:layout.splice(index,1)[0];
  group.title=title;group.tip=tip;
  layout.splice(position==='end'?layout.length:Number(position),0,group);
}
function historyStep(state,from,to){
  if(!from.length)return state;
  to.push(clone(state));return from.pop();
}
function search(state,query='',part='',flag=''){
  const q=query.trim().toLowerCase(),terms=q.split(/\s+/);
  const found=ids.filter(id=>{
    const c=cards[id],index=[id,c.title,c.part,c.quote,c.question,c.label,c.prompt,c.forIt,c.against,c.homes,c.skills,c.story,c.purpose,
      ...Object.values(state.layouts).map(groups=>groups.find(g=>g.ids.includes(id))?.title),state.notes[id]||''].join(' ').toLowerCase();
    return (!part||part===c.part)&&(!flag||(flag==='notes'?state.notes[id]?.trim():state.flags[id]===flag))&&terms.every(t=>index.includes(t));
  });
  const rank=id=>id.toLowerCase()===q?0:cards[id].title.toLowerCase().includes(q)?1:2;
  return found.sort((a,b)=>rank(a)-rank(b)||a.localeCompare(b));
}

return {cards,views,revision,ids,viewNames,flags,clone,own,fresh,reverse,fail,exists,validate,indirect,markdown,relocate,editSection,historyStep,search};
}
if(typeof module!=='undefined' && module.exports)module.exports=rundownModel;
