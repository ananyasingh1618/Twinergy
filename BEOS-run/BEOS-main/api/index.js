/* Runs the Twinergy backend as a Vercel function. Vercel serves the static site; only /api/* reaches this file. */
const { createApp } = require('../server/server.js');

// Only /tmp is writable on Vercel, and it is temporary: published results and issues can be lost.
const app = createApp({ dataDir: process.env.DATA_DIR || '/tmp/twinergy-data', secure: true, trustProxy: true });

module.exports = (req, res) => app.server.emit('request', req, res);
