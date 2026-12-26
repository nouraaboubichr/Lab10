const express = require('express');
const { message, getData } = require('./handlers');
const app = express();
const PORT = process.env.PORT || 80;
app.get('/', (req, res) => res.send(message));
app.get('/data', async (req, res) => {
  try { res.json(await getData()); }
  catch { res.status(502).json({ error: 'API unavailable' }); }
});
app.listen(PORT, '0.0.0.0', () => console.log('Web server listening on port ' + PORT));
