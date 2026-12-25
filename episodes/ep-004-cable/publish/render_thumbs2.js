// node render_thumbs2.js -> thumbnail-whale/pigeon/ship/globe.jpg (1920x1080), next to this file
const path=require("path"),{pathToFileURL}=require("url"),{execSync}=require("child_process");
const {chromium}=require(path.join(execSync("npm root -g").toString().trim(),"playwright"));
(async()=>{const b=await chromium.launch({channel:"chrome",args:["--allow-file-access-from-files"]});
for(const v of (process.argv.length>2?process.argv.slice(2):["whale","pigeon","ship","globe"])){const p=await b.newPage({viewport:{width:1920,height:1080}});
p.on("pageerror",e=>{console.error(v,e.message);process.exitCode=1});
await p.goto(pathToFileURL(path.join(__dirname,"thumbnail2.html")).href+"#"+v);await p.waitForFunction("window.ready");await p.waitForTimeout(400);
await p.screenshot({path:path.join(__dirname,`thumbnail-${v}.jpg`),type:"jpeg",quality:92});}
await b.close()})();
