'use strict';
// No browser, server, package install or real user state. Exercise the same model the board uses.
const assert = require('node:assert/strict');
const {execFileSync} = require('node:child_process');
const path = require('node:path');
const fs = require('node:fs');
const root = path.resolve(__dirname, '..');
const bundle = JSON.parse(execFileSync('python3',[path.join(__dirname,'build.py'),'--data'],{encoding:'utf8',maxBuffer:8e6}));
const model = require('./model.js')(bundle);
const {fresh,validate,historyStep,relocate,editSection,clone,search,markdown,cards,ids,reverse,indirect} = model;
const read = f => fs.readFileSync(path.join(root,f),'utf8');
const source=read('index.html'),embedded=source.match(/<script type="application\/json" id="evidence">([^]*?)<\/script>/)[1];
assert.deepEqual(JSON.parse(embedded),bundle);
assert(source.includes(read('tool/model.js')));
assert(source.includes(read('tool/app.js')));
assert(source.includes("connect-src 'none'"));
assert(!/<(?:script|iframe|img|link|source)[^>]+(?:src|href)\s*=\s*["'](?:https?:|\/\/)/i.test(source));
assert(!/@@[A-Z]+@@/.test(source));
const app=read('tool/app.js'), shell=read('tool/shell.html');
assert(app.includes("$('inspector').hidden=!open"));
assert(source.includes('[hidden]{display:none!important}'));
const referenceIDs=new Set([...app.matchAll(/(?<!\$)\$\('([^']+)'\)/g)].map(m=>m[1]));
const elementIDs=new Set([...(shell+app).matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]));
for(const id of referenceIDs)assert(elementIDs.has(id),'Unknown reference '+id);
const buttons=[...app.matchAll(/button\('([^']+)'/g),...shell.matchAll(/\bdata-act="([^"]+)"/g)].map(m=>m[1]);
const handled=new Set([...app.matchAll(/case '([^']+)'/g)].map(m=>m[1]));
for(const action of new Set(buttons))assert(handled.has(action)||['sourcecase','resultcase'].includes(action),'No click handler for '+action);
for(const id of Object.keys(bundle.cards))assert(read(bundle.cards[id].path).includes('../index.html#'+id));
assert.deepEqual(bundle.exercise.sources.map(row=>row.length),[3,3,3,3]);
assert.deepEqual(bundle.exercise.cases.map(row=>row.length),[4,4]);
assert(bundle.exercise.sources[2][0].includes('same 20 runs'));
assert(bundle.exercise.cases[0][1].includes('No control passed'));
assert(bundle.exercise.cases[1][1].includes('One of 10 controls passed'));
assert(bundle.exercise.cases[0][3].includes('Unproved'));
assert(bundle.exercise.cases[1][3].includes('Contradicted'));
console.log('PASS · Static references to controls, card links, four example sources and the corrected comparison');
const viewCards = (s,k) => s.layouts[k].flatMap(g=>g.ids);
const state = fresh();
assert.deepEqual(validate(JSON.parse(JSON.stringify(state))), state);
assert.equal(viewCards(state,'table').length,9);
for(const key of ['story','homes','needs']){
  assert.deepEqual(viewCards(state,key).sort(),[...ids].sort());
}
console.log('PASS · Standalone data, local model, no external resource loads, opening nine and three complete arrangements');
const outline=fresh();outline.view='story';
const originalOutline=clone(outline);
for(let i=0;i<outline.layouts.story.length-1;i++){
  const g=outline.layouts.story[i],dest=i+1;
  editSection(outline,g.key,g.title,g.tip,dest);
  assert.deepEqual(outline.layouts.story[dest],originalOutline.layouts.story[0]);
}
for(let i=outline.layouts.story.length-1;i>0;i--){
  const g=outline.layouts.story[i];
  editSection(outline,g.key,g.title,g.tip,i-1);
}
assert.deepEqual(outline,originalOutline);
console.log('PASS · Moved one complete narrative section to the end and back with every card intact');
let s = fresh();
const story = clone(s.layouts.story), table = s.layouts.table;
relocate(s,'AT11',table[1].key,'EV07');
assert.deepEqual(table[1].ids,['EV09','AT11','EV07','EV14']);
assert.deepEqual(table[0].ids,['GL04','AT12']);
relocate(s,'EV14',table[1].key,'EV09');
assert.equal(table[1].ids[0],'EV14');
relocate(s,'EV25',table[1].key);
assert.equal(table[1].ids.at(-1),'EV25');
assert.deepEqual(s.layouts.story,story);
assert.equal(new Set(viewCards(s,'table')).size,10);
const beforeWrong=clone(s);
assert.throws(()=>relocate(s,'EV07','bogus'),'Missing target');
assert.throws(()=>relocate(s,'EV07',table[0].key,'EV25'));
assert.deepEqual(s,beforeWrong);
editSection(s,'custom','One more pass?','What changed?',1);
assert.equal(s.layouts.table[1].title,'One more pass?');
relocate(s,'AT11','custom');
editSection(s,'custom','When to stop','A short example','end');
assert.equal(s.layouts.table.at(-1).ids[0],'AT11');
assert.equal(s.layouts.table.at(-1).title,'When to stop');
assert.deepEqual(validate(s),s);
console.log('PASS · Moving within and across sections, adding a card, section naming and order, independent views, invalid move safety');
s.notes.AT11='Which criterion still fails?\nShow the original request.';
s.flags.AT11='discuss';
s.notes.EV07='Verbatim • ä ß 🌐 & #';
const snapshot=clone(s);
assert.deepEqual(validate(snapshot),snapshot);
assert.deepEqual(search(s,'criterion still'),['AT11']);
assert.deepEqual(search(s,'','', 'discuss'),['AT11']);
assert.equal(search(s,'EV14')[0],'EV14');
assert(search(s,'96–99').includes('EV25'));
assert.deepEqual(new Set(search(s,'','','notes')),new Set(['AT11','EV07']));
assert(markdown(s).includes('When to stop'));
assert(markdown(s).includes('> Show the original request.'));
assert(markdown(s).includes('Verbatim • ä ß 🌐 & #'));
assert(markdown(s).indexOf('### AT11')>markdown(s).indexOf('### EV25'));
const history=[clone(s)],forward=[];
relocate(s,'AT11',s.layouts.table[0].key);
s=historyStep(s,history,forward);
assert.deepEqual(s,snapshot);
s=historyStep(s,forward,history);
assert.notDeepEqual(s,snapshot);
assert.equal(s.notes.AT11,snapshot.notes.AT11);
console.log('PASS · Flags and multiline notes, search by ID and evidence, UTF-8, reading order, save/load round trip, undo/redo');
for(const change of [
  d=>d.view=['story'],d=>d.selected='ZZ99',d=>d.notes=null,d=>d.flags=[],
  d=>d.revision='earlier',d=>d.format='other',d=>d.layouts.story.pop(),
  d=>d.layouts.table[0].ids.push('AT11'),d=>d.layouts.table[0].ids.push('XY67'),
  d=>d.layouts.homes[0].key=d.layouts.homes[1].key,d=>d.notes.XX00='absent',
  d=>d.notes.EV01={note:'not a string'},d=>d.flags.AT11='approved',d=>d.layouts.needs=[],
  d=>d.layouts.skills[0].title=' ',d=>d.layouts.story[0].key='../test'
]){
  const bad=clone(snapshot);change(bad);assert.throws(()=>validate(bad));
  assert.deepEqual(validate(snapshot),snapshot);
}
assert.throws(()=>validate(null));
console.log('PASS · Rejected malformed and incompatible imports without altering the good snapshot');
let edges=0;
for(const k of ids){
  assert(Array.isArray(cards[k].needs));assert(cards[k].forIt&&cards[k].against&&cards[k].quote&&cards[k].prompt);
  for(const dep of cards[k].needs){assert(reverse[dep].includes(k));edges++;}
  const reachable=indirect(k);
  assert(!reachable.includes(k));assert.equal(reachable.length,new Set(reachable).size);
  assert(!reachable.some(d=>reverse[k].includes(d)));
}
assert(reverse.EV14.includes('EV15'));assert(indirect('EV14').includes('EV16'));
assert.equal(cards.AT11.source.includes('J14-daily-refinement.txt'),true);
assert(cards.EV25.quote.includes('96%-99%'));
console.log('PASS · '+ids.length+' independent files and '+edges+' trace links with reverse and indirect traversal');
// Moving every card across each oversized view exercises ordering, loss and duplication invariants.
for(const view of ['story','needs','homes']){
 const test=fresh();test.view=view;
 for(const [i,id] of ids.entries()){
   const g=test.layouts[view][(i*19+3)%test.layouts[view].length];
   relocate(test,id,g.key,g.ids[0]||'');
 }
 assert.deepEqual(validate(test),test);
 assert.deepEqual(viewCards(test,view).sort(),[...ids].sort());
}
console.log('PASS · '+(3*ids.length)+' additional moves across complete arrangements, with no omissions or duplicates');
