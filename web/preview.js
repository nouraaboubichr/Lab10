// Aperçu local du message partagé, sans Express ni Docker.
const http = require('node:http');
const { message } = require('./handlers');
const port = Number(process.env.PORT || 8080);
http.createServer((req, res) => {
  if (req.url !== '/') { res.writeHead(404); return res.end('Not found'); }
  res.writeHead(200, {'Content-Type': 'text/plain; charset=utf-8'});
  res.end(message);
}).listen(port, '127.0.0.1', () => console.log('Local preview: http://127.0.0.1:' + port));
