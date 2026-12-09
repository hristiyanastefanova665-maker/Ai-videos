const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1123,height:1587},deviceScaleFactor:3});
await p.goto('file://'+__dirname+'/calendar-2027.html');await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:__dirname+'/calendar-2027-A3.pdf',width:'297mm',height:'420mm',printBackground:true});
await p.screenshot({path:__dirname+'/calendar-2027-A3.png'});await b.close();})();
