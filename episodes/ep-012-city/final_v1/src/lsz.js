// node lsz.js [part of a name]: the pictures there are (name wxh), without printing sizes.js
const fs=require("fs");global.window={};window.V4_SIZES={};try{eval(fs.readFileSync(__dirname+"/shared/assets/city/sizes.js","utf8"))}catch(e){console.log(String(e).slice(0,100))}
const Z=window.V4_SIZES,q=process.argv[2]||"";console.log(Object.keys(Z).filter(k=>k.startsWith("city/")&&k.includes(q)).map(k=>k.slice(5)+" "+Z[k][1]+"x"+Z[k][2]).join("; "));
