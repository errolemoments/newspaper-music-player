// Prepares the generated Android project: The Newspaper icons, black splash, and plain-http access for Plex on your home network.
const fs = require('fs');
const path = require('path');
const res = 'android/app/src/main/res';
function copyDir(src, dst) {
  for (const f of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, f.name), d = path.join(dst, f.name);
    if (f.isDirectory()) { fs.mkdirSync(d, { recursive: true }); copyDir(s, d); }
    else fs.copyFileSync(s, d);
  }
}
copyDir('build/android-res', res);
for (const dir of fs.readdirSync(res)) {
  if (!dir.startsWith('drawable')) continue;
  const splash = path.join(res, dir, 'splash.png');
  if (fs.existsSync(splash)) fs.copyFileSync('build/android-res/mipmap-xxxhdpi/ic_launcher.png', splash);
}
const f = 'android/app/src/main/AndroidManifest.xml';
let x = fs.readFileSync(f, 'utf8');
if (!x.includes('usesCleartextTraffic')) x = x.replace('<application', '<application android:usesCleartextTraffic="true"');
fs.writeFileSync(f, x);
console.log('Android project ready: The Newspaper icons and local Plex access');
