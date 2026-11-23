// VIDEO BRAND: the only file a new OS owner edits for reels. scripts/new-reel.mjs copies it into every new reel as brand.js.
// handle = the on-screen watermark and end card (@shadabdoai for IG reels only; never a website).
// No face photo in reels (Nov 18 rule: faceless motion-graphics reels only).
const BRAND={handle:'@shadabdoai',name:'Shadab Shams'};
document.getElementById('wm').textContent=BRAND.handle;
