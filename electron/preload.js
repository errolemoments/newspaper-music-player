const { contextBridge, ipcRenderer } = require('electron');

contextBridge.exposeInMainWorld('thuyca', {
  platform: process.platform,
  arch: process.arch,
  autoInstall: process.platform === 'win32',
  check: () => ipcRenderer.invoke('upd-check'),
  install: () => ipcRenderer.send('upd-install'),
  onUpdate: cb => ipcRenderer.on('upd', (_e, d) => cb(d))
});
