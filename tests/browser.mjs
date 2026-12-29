import { chromium } from 'playwright';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const root = process.cwd();
await fs.mkdir('browser-evidence', {recursive:true});
const browser = await chromium.launch({headless:true});
const evidence = [];
try {
  for (const [device,viewport] of Object.entries({desktop:{width:1280,height:850},mobile:{width:390,height:844}})) {
    const page = await browser.newPage({viewport,locale:'pt-BR'});
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    const open = async path => page.goto(pathToFileURL(resolve(root,path)).href);
    const fit = async () => assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth + 1),device+' horizontal overflow');
    await open('demo/index.html');
    await fit();
    await page.getByRole('link',{name:'Abrir painel comercial'}).click();
    await page.waitForURL('**/analise-vendas-sql/dashboard.html');
    for (const [dimension,expected] of Object.entries({month:[1415,1939,1594],category:[2900,1398,650],region:[3151,1288,509],channel:[3280,1668]})){
      await page.selectOption('#dimension',dimension);
      const values = await page.locator('#chart progress').evaluateAll(nodes=>nodes.map(n=>Number(n.value)));
      assert.deepEqual(values,expected);
    }
    await page.selectOption('#dimension','month');
    await fit();
    await page.screenshot({path:'browser-evidence/comercial-'+device+'.png',fullPage:true});
    await open('demo/index.html');
    await page.getByRole('link',{name:'Abrir painel logístico'}).click();
    await page.waitForURL('**/analise-logistica/dashboard.html');
    const k = async (label,value) => assert.equal((await page.locator('[data-kpi="'+label+'"]').innerText()).trim(),value);
    await k('Pedidos','150');await k('OTD','63,28%');await k('OTIF','54,69%');
    await fit();
    await page.screenshot({path:'browser-evidence/logistica-'+device+'.png',fullPage:true});
    await page.selectOption('#region','Sul');await k('Pedidos','52');await k('OTIF','54,35%');
    await page.selectOption('#region','');await page.selectOption('#carrier','Transportadora B');await k('OTIF','50,00%');
    await page.selectOption('#carrier','');await page.selectOption('#month','2026-03');await k('OTIF','48,15%');
    await fit();
    assert.deepEqual(errors,[]);
    evidence.push(device+': 4 distribuições comerciais, 3 filtros logísticos, navegação e largura do layout — OK');
    await page.close();
  }
} finally { await browser.close(); }
await fs.writeFile('browser-evidence/resultado.txt',evidence.join('\n')+'\n');
console.log(evidence.join('\n'));
