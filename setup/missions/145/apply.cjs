// mission 145: put the gated Claude plugin store LinkedIn post on the board (add.mjs runs the ship lock again), then add C1, C2, hooks and the post date.
const fs=require('fs'),path=require('path'),{spawnSync}=require('child_process');
const cfg=require('./bundle.json');const F=cfg.folder;const BOARD='dashboard/board.json';
const b0=JSON.parse(fs.readFileSync(BOARD,'utf8'));
const keys=Object.keys(b0.routing||{});console.log('routing types: '+keys.join(', '));
const liPieces=b0.pieces.filter(p=>p.status&&('linkedin' in p.status));const last=liPieces[liPieces.length-1]||{};
const type=last.type&&keys.includes(last.type)?last.type:(keys.find(k=>/^linkedin$/i.test(k))||keys.find(k=>/linkedin|li/i.test(k)));
if(!type){console.log('NO LINKEDIN TYPE');process.exit(1);}console.log('type: '+type+' -> '+(b0.routing[type]||[]).join(', '));
const ex=b0.pieces.find(p=>p.files&&typeof p.files.main==='string'&&/files\//.test(p.files.main)&&!/^https?:/.test(p.files.main));
const pre=ex&&ex.files.main.startsWith('dashboard/')?'dashboard/':'';console.log('file path style: '+(ex?ex.files.main:'(none found)'));
const main=pre+'files/2026-11-26/li-claude-plugins-36.gif',cover=pre+'files/2026-11-26/li-claude-plugins-36.png';
for(const f of ['dashboard/files/2026-11-26/li-claude-plugins-36.gif','dashboard/files/2026-11-26/li-claude-plugins-36.png'])if(!fs.existsSync(f)){console.log('MISSING '+f);process.exit(1);}
const r=spawnSync('node',['dashboard/add.mjs','--type',type,'--title','Claude plugin store: 36 plugins in 6 folders','--made','2026-11-24','--main',main,'--cover',cover,'--pin',cover,'--captions',F,'--thumb',F+'/claude-plugins-36.png','--note','LinkedIn Thu Nov 26, 12-13 PKT. GIF on LinkedIn, PNG for FB profile and Pinterest. Charlie logo-roster template in my style.','--style','Charlie logo roster'],{encoding:'utf8'});
process.stdout.write((r.stdout||'')+(r.stderr||''));if(r.status!==0||!/ADDED|already on the board/.test(r.stdout||'')){console.log('ADD FAILED');process.exit(1);}
const b=JSON.parse(fs.readFileSync(BOARD,'utf8'));const p=b.pieces.find(x=>x.id==='2026-11-24-claude-plugin-store-36-plugins-in-6-folders')||b.pieces[b.pieces.length-1];
const rd=f=>fs.readFileSync(path.join(F,f),'utf8').replace(/\r\n/g,'\n').trim();
p.copy=p.copy||{};p.copy.linkedin=p.copy.linkedin||[];
if(!p.copy.linkedin.some(x=>/C1/.test(x.label)))p.copy.linkedin.push({label:'C1 (first comment, post right after)',text:rd('c1.txt')},{label:'C2 (second comment)',text:rd('c2.txt')},{label:'5 hook options',text:rd('hooks.txt')});
for(const k of Object.keys(p.status||{})){if(!p.copy[k]){const alias=/^facebook/.test(k)?'facebook':/substack/.test(k)?'substack_note':/^x/.test(k)?'x':/pinterest/.test(k)?'pinterest':null;if(alias&&p.copy[alias])p.copy[k]=p.copy[alias];}}
const dk=['due','day','date','scheduled','slot','post_on'].find(k=>last[k]!==undefined);if(dk){p[dk]=cfg.due;console.log('date field '+dk+' = '+cfg.due);}else{p.due=cfg.due;console.log('date field due = '+cfg.due+' (no date field seen on older LinkedIn pieces)');}
const miss=Object.keys(p.status||{}).filter(k=>!p.copy[k]);console.log('tabs: '+Object.keys(p.status||{}).join(', ')+(miss.length?' | NO CAPTION: '+miss.join(', '):' | every tab has a caption'));
fs.writeFileSync(BOARD,JSON.stringify(b,null,1)+'\n');console.log('APPLIED '+p.id);
