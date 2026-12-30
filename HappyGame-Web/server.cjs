require('./build.cjs')
require('http').createServer((req,res)=>{res.setHeader('Content-Type','text/html; charset=utf-8');require('fs').createReadStream('index.html').pipe(res)}).listen(5173,'127.0.0.1')
