import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import {fileURLToPath} from 'node:url';
const root=new URL('./',import.meta.url);
const html=fs.readFileSync(new URL('dashboard.html',root),'utf8');
const select={value:'month',addEventListener(e,fn){this.change=fn}},chart={innerHTML:''};
vm.runInNewContext(html.match(/<script>([\s\S]*?)<\/script>/)[1],{document:{getElementById:id=>id==='dimension'?select:chart}});
for(const [dim,file] of Object.entries({month:'monthly_sales',category:'category_sales',region:'regional_sales',channel:'channel_sales'})){
 select.value=dim;select.change();
 const csv=fs.readFileSync(new URL('reports/'+file+'.csv',root),'utf8').trim().split(/\r?\n/);
 const header=csv[0].split(',');const col=header.findIndex(h=>h==='revenue_brl');
 const expected=csv.slice(1).map(row=>Number(row.split(',')[col])).sort((a,b)=>a-b);
 const found=[...chart.innerHTML.matchAll(/value="([0-9.]+)"/g)].map(m=>Number(m[1])).sort((a,b)=>a-b);
 assert.deepEqual(found,expected,dim);assert.equal(found.reduce((a,b)=>a+b,0),4948);
}
console.log('PASS: four dimension charts match SQL reports (simulated DOM)');
