import {chromium} from 'playwright';
import assert from 'node:assert/strict';
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
const browser=await chromium.launch();
try {
  for(const viewport of [{width:1280,height:850},{width:390,height:844}]) {
    const page=await browser.newPage({viewport});
    const errors=[];
    page.on('pageerror',e=>errors.push(e.message));
    const fit=async()=>assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'horizontal overflow');
    await page.goto(pathToFileURL(resolve('pages-site/index.html')).href);
    await fit();
    await page.getByRole('link',{name:'Abrir painel COVID-19'}).click();
    await page.waitForURL('**/covid/index.html');
    assert.equal(await page.locator('#uf option').count(),27);
    assert.ok(await page.locator('.bar').count()>0);
    await page.selectOption('#uf','RJ');
    await page.selectOption('#metric','deaths');
    assert.match(await page.locator('#heading').innerText(),/Óbitos.*RJ/);
    await fit();
    assert.deepEqual(errors,[]);
    await page.close();
    console.log('PASS: Pages index and COVID snapshot filters at '+viewport.width+'px');
  }
} finally {await browser.close()}
