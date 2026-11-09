// VIDEO BRAND: the only file a new OS owner edits for reels. scripts/new-reel.mjs copies it into every new reel as brand.js.
// handle = the on-screen watermark and end card. Never a website. name = end card name. face = path inside the reel folder.
const BRAND={handle:'@shadabdoai',name:'Shadab Shams',face:'as/face.png'};
document.getElementById('wm').textContent=BRAND.handle;
