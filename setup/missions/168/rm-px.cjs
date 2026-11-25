// node rm-px.cjs FROM TO : remove old Pascio-template still carousels (-px-, type carousel, never posted) dated FROM..TO
const fs=require('fs');const F='dashboard/board.json';const b=JSON.parse(fs.readFileSync(F,'utf8'));const [from,to]=process.argv.slice(2);
const gone=[];b.pieces=b.pieces.filter(q=>{const old=q.type==='carousel'&&String(q.id).includes('-px-')&&!String(q.id).includes('-px-rf-')&&q.due>=from&&q.due<=to;const posted=q.posted&&Object.values(q.posted).some(Boolean);if(old&&!posted){gone.push(q.id);return false}return true});
fs.writeFileSync(F,JSON.stringify(b,null,1)+'\n');console.log('RMPX removed',gone.length,'|',gone.join(' '));
