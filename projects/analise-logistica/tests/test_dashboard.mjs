import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const dir=path.dirname(fileURLToPath(import.meta.url));
function load(file, ids){
 const els=Object.fromEntries(ids.map(id=>[id,{value:'',innerHTML:'',options:[],add(x){this.options.push(x)},addEventListener(e,fn){this.change=fn}}]));
 const script=fs.readFileSync(file,'utf8').match(/<script>([\s\S]*?)<\/script>/)[1];
 vm.runInNewContext(script,{document:{getElementById:id=>els[id]},Option:class{constructor(text,value){this.text=text;this.value=value}}});
 return els;
}
const e=load(path.resolve(dir,'../dashboard.html'),['region','carrier','month','cards','bars','rows']);
const k=(key,v)=>assert.ok(e.cards.innerHTML.includes('data-kpi="'+key+'">'+v+'<'),key+' expected '+v);
k('Pedidos','150');k('OTD','63,28%');k('OTIF','54,69%');
e.region.value='Sul';e.region.change();k('Pedidos','52');k('OTIF','54,35%');
e.region.value='';e.carrier.value='Transportadora B';e.carrier.change();k('OTIF','50,00%');
e.carrier.value='';e.month.value='2026-03';e.month.change();k('OTIF','48,15%');
e.month.value='2099-01';e.month.change();k('Pedidos','0');k('OTIF','—');assert.ok(e.bars.innerHTML.includes('Sem dados'));
console.log('PASS: JS dashboard totals, filter interactions and empty subset (simulated DOM, not a real browser)');
