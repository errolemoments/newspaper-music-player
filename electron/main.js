const { app, BrowserWindow, shell, ipcMain } = require('electron');
const path = require('path');

let autoUpdater = null;
try { autoUpdater = require('electron-updater').autoUpdater; } catch (e) { autoUpdater = null; }
// Windows installs updates itself. macOS only allows silent updates for code-signed apps,
// so on Mac the app checks GitHub and offers the new .dmg instead.
const canAutoInstall = process.platform === 'win32' && !!autoUpdater && app.isPackaged;
let win;

function createWindow() {
  win = new BrowserWindow({
    width: 1280,
    height: 840,
    minWidth: 380,
    minHeight: 600,
    backgroundColor: '#000000',
    title: 'The Newspaper',
    titleBarStyle: process.platform === 'darwin' ? 'hiddenInset' : 'default',
    autoHideMenuBar: true,
    webPreferences: {
      preload: path.join(__dirname, 'preload.js'),
      contextIsolation: true,
      nodeIntegration: false,
      // Lets the app talk to your Plex server, plex.tv and GitHub directly.
      webSecurity: false,
      autoplayPolicy: 'no-user-gesture-required'
    }
  });
  // Links such as Plex sign-in, GitHub and update downloads open in your normal browser.
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (/^https?:/.test(url)) shell.openExternal(url);
    return { action: 'deny' };
  });
  win.loadFile(path.join(__dirname, '..', 'www', 'index.html'));
}

function send(d) { if (win && !win.isDestroyed()) win.webContents.send('upd', d); }

if (canAutoInstall) {
  autoUpdater.autoDownload = true;
  autoUpdater.autoInstallOnAppQuit = true;
  autoUpdater.on('update-available', i => send({ state: 'downloading', version: i.version }));
  autoUpdater.on('update-not-available', () => send({ state: 'none' }));
  autoUpdater.on('update-downloaded', i => send({ state: 'ready', version: i.version }));
  autoUpdater.on('error', e => send({ state: 'error', message: String(e && e.message || e) }));
}

ipcMain.handle('upd-check', async () => {
  if (!canAutoInstall) return null;
  const r = await autoUpdater.checkForUpdates();
  return r && r.updateInfo ? r.updateInfo.version : null;
});
ipcMain.on('upd-install', () => { if (canAutoInstall) autoUpdater.quitAndInstall(); });
ipcMain.on('app-version', e => { e.returnValue = app.getVersion(); });

app.whenReady().then(() => {
  createWindow();
  if (canAutoInstall) {
    setTimeout(() => autoUpdater.checkForUpdates().catch(() => {}), 10000);
    setInterval(() => autoUpdater.checkForUpdates().catch(() => {}), 6 * 3600 * 1000);
  }
});
app.on('window-all-closed', () => { if (process.platform !== 'darwin') app.quit(); });
app.on('activate', () => { if (BrowserWindow.getAllWindows().length === 0) createWindow(); });
