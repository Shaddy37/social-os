// Mission 76 (Nov 15): IG account switch, certificate carousel to Mon, 2 IG singles, 2 FB group posts, 3 X posts on the board.
const fs=require('fs');const P=JSON.parse(fs.readFileSync('setup/missions/76/pieces.json','utf8'));
const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));const R=b.routing||{};
console.log('ROUTING',JSON.stringify(R));
const key=(re,d)=>Object.keys(R).find(k=>re.test(k))||d;
const ex=b.pieces.map(p=>(p.files||{}).main||'').find(m=>/files\//.test(m)&&!/^https?:/.test(m));const pre=ex?ex.slice(0,ex.indexOf('files/')):'';
const MADE='2026-11-15',DUE='2026-11-16',DIR='files/2026-11-16/';
const blk=(label,text)=>({label,text});
function fill(p,main,pin){for(const k of Object.keys(p.status)){if((p.copy[k]||[]).length)continue;p.copy[k]=/pinterest/i.test(k)&&pin?pin:main;}}
function put(p){const i=b.pieces.findIndex(q=>q.id===p.id);if(i>=0){p.status=b.pieces[i].status;p.posted=b.pieces[i].posted;b.pieces[i]=p}else b.pieces.push(p);
 const empty=Object.keys(p.status).filter(k=>!(p.copy[k]||[]).length);const fm=(p.files.main||'').replace(pre,'');
 console.log('FINAL',p.id,'| type',p.type,'| due',p.due,'| tabs',Object.keys(p.status).join(','),'| empty caption tabs:',empty.length?empty.join(','):'none','| file',/^files\//.test(fm)?fs.existsSync('dashboard/'+fm):fm,'| thumb',p.thumb?fs.existsSync('dashboard/'+p.thumb):'none');}
const st=t=>Object.fromEntries((R[t]||[]).map(q=>[q,'ready']));
// 1. certificate carousel -> Mon Nov 16
const cs=b.pieces.filter(p=>/carousel/i.test(p.type||''));cs.forEach(p=>console.log('CAROUSEL',p.id,'|',p.title,'| due',p.due||p.made,'|',JSON.stringify(p.status)));
const cert=cs.filter(p=>/certif/i.test(p.id+' '+p.title));
if(!cert.length)console.log('NO CERT CAROUSEL FOUND');
for(const p of cert){const was=p.due||p.made;p.due=DUE;for(const k in p.status)if(p.status[k]==='skipped'||p.status[k]==='missed')p.status[k]='ready';console.log('FINAL CERT',p.id,'| due',was,'->',p.due,'|',JSON.stringify(p.status));}
// 2. IG singles
const ST=key(/single/,'single');
for(const s of P.singles){const id='ig-2026-11-16-'+s.slug;
 const pin=[blk('Title',s.pin_title),blk('Description',s.pin_desc),blk('Link','https://shadabdoai.substack.com')];
 const p={id,type:ST,title:s.title,made:MADE,due:DUE,note:s.note,format:'image',files:{main:pre+DIR+'ig-'+s.slug+'.png'},status:st(ST),posted:{},
  copy:{instagram:[blk('Caption',s.instagram)],facebook:[blk('Profile caption',s.facebook)],pinterest:pin},alt:s.alt,thumb:'assets/thumbs/'+id+'.png'};
 fill(p,[blk('Caption',s.instagram)],pin);put(p);}
// 3. FB group posts
const GT=key(/group/,key(/^fb|facebook/,'facebook'));
for(const g of P.groups){const id='fb-2026-11-16-'+g.slug;
 const blocks=g.v.map((t,i)=>blk('Version '+(i+1)+' (rotate across groups)',t));blocks.push(blk('First comment',g.comment));
 const p={id,type:GT,title:g.title,made:MADE,due:DUE,note:g.note,format:'image',style:g.look,files:{main:pre+DIR+'fb-'+g.slug+'.png'},status:st(GT),posted:{},
  copy:{facebook_group:blocks},alt:g.alt,thumb:'assets/thumbs/'+id+'.png',how:'Post V1 in one group, V2 in the next, V3 in the third. Comment goes in the first comment. Reply to every comment in the first hour.'};
 if(!Object.keys(p.status).length)p.status={facebook_group:'ready'};
 fill(p,blocks,[blk('Title',g.title.replace(/^FB group[^:]*: /,'')),blk('Description',g.alt)]);put(p);}
// 4. X posts
const XT=key(/^x$/,key(/^x/,'x'));const find=re=>b.pieces.find(p=>re.test((p.id||'')+' '+(p.title||'')));
const src=[b.pieces.find(p=>p.id==='li-2026-11-14-one-shot-reel'),find(/hassabis|demis/i),find(/dartmouth/i)];
const txt=[];P.x.forEach((x,i)=>{const s=src[i]||{};const id='x-2026-11-16-'+(i+1);
 const blocks=[blk('Main post ('+x.time+')',x.main),...x.replies.map((r,j)=>blk('Reply '+(j+1),r))];
 const p={id,type:XT,title:'X '+(i+1)+': '+x.main.split('\n')[0],made:MADE,due:DUE,note:x.time+' · '+x.media+(s.id?' · media from '+s.id:' · MEDIA PIECE NOT FOUND'),format:'post',
  files:{main:(s.files||{}).main||''},status:st(XT),posted:{},copy:{x:blocks},...(s.thumb?{thumb:s.thumb}:{})};
 if(!Object.keys(p.status).length)p.status={x:'ready'};fill(p,blocks,[blk('Title',x.main.split('\n')[0]),blk('Description',x.main.replace(/\n⠀\n/g,' ').replace(/\n/g,' '))]);put(p);
 txt.push(`POST ${i+1} · ${x.time} PKT · media: ${x.media}`,'','MAIN POST',x.main,'',...x.replies.flatMap((r,j)=>['REPLY '+(j+1),r,'']),'----------','');});
fs.mkdirSync('x/2026-11-16',{recursive:true});fs.writeFileSync('x/2026-11-16/X-posts-2026-11-16.txt','\uFEFF'+txt.join('\n').replace(/\n\n/g,'\n⠀\n').replace(/\n/g,'\r\n'));
// 5. Instagram account switch
const W='data/watchlist.json';const w=JSON.parse(fs.readFileSync(W,'utf8'));delete w.me.instagram_old;w.me.instagram='shadab.do.ai';w.me._instagram_note='Nov 15, 2026: old account shadabdoai removed. Track shadab.do.ai only. data/me/study-instagram* is still the old account until the next study-me:instagram run.';
fs.writeFileSync(W,JSON.stringify(w,null,2)+'\n');console.log('FINAL watchlist me.instagram',w.me.instagram,'| old key gone',!('instagram_old' in w.me));
fs.copyFileSync(F,F+'.bak');fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');console.log('FINAL board pieces',b.pieces.length);
