// O mesmo cuidado de isolar.py, para o Node: só a própria máquina.
const net = require('node:net');
const original = net.Socket.prototype.connect;
const locais = new Set(['localhost', '127.0.0.1', '::1', undefined, null, '']);
net.Socket.prototype.connect = function (...args) {
  const a = Array.isArray(args[0]) ? args[0][0] : args[0];
  const destino = a && typeof a === 'object' ? a.host : typeof args[1] === 'string' ? args[1] : undefined;
  if (!locais.has(destino)) throw new Error(`o curso só usa a sua máquina, e não ${destino}`);
  return original.apply(this, args);
};
