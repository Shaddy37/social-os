// Repo-local Substack context/scaffold/records. No network, publish or paid actions.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
export const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
export const read=(p)=>JSON.parse(fs.readFileSync(p,'utf8'));
export function inside(root,rel){
 if(typeof rel!=='string'||!rel||path.isAbsolute(rel)||rel.includes('\\')) throw Error('Expected a relative repo path');
 const base=path.resolve(root),p=path.resolve(base,rel);
 if(p===base||!p.startsWith(base+path.sep)) throw Error('Path escapes repository');
 let q=p;while(!fs.existsSync(q)&&q!==base)q=path.dirname(q);
 const resolved=fs.realpathSync(q);if(resolved!==fs.realpathSync(base)&&!resolved.startsWith(fs.realpathSync(base)+path.sep))throw Error('Symlink escapes repository');
 return p;
}
export function save(p,j){fs.writeFileSync(p,JSON.stringify(j,null,2)+'\n');}
export function validDate(x){return typeof x==='string'&&/^\d{4}-\d{2}-\d{2}$/.test(x)&&!Number.isNaN(Date.parse(x))&&new Date(x+'T00:00:00Z').toISOString().slice(0,10)===x;}
export function validURL(x){try{return ['https:','http:'].includes(new URL(x).protocol);}catch{return false;}}
export function validateSignal(s){
 const e=[];for(const k of ['id','surface','url','reader_job','evidence_class'])if(typeof s[k]!=='string'||!s[k].trim())e.push('signal missing '+k);
 if(!validURL(s.url))e.push('signal needs an actual HTTP source URL');
 if(!validDate(s.captured_at))e.push('invalid capture date');
 if(s.published_at!==null&&s.published_at!==undefined&&!validDate(s.published_at))e.push('invalid published date');
 if(s.owned_metrics!=null&&(!s.owned_metrics.provenance||!s.owned_metrics.window))e.push('owned metrics need provenance and window');
 return e;
}
export function validateFeedback(f){
 const e=[];for(const k of ['id','quote','source','rule','scope','kind','status'])if(typeof f[k]!=='string'||!f[k].trim())e.push('feedback missing '+k);
 if(!['substack','shared'].includes(f.scope)&&!/^issue:[a-z0-9][a-z0-9-]*$/.test(f.scope||''))e.push('feedback scope must be substack, shared or issue:slug');
 if(!['preference','correction','approval','rejection','voice_sample','metric_observation'].includes(f.kind))e.push('invalid feedback kind');
 if(!['pending','confirmed','superseded'].includes(f.status))e.push('invalid feedback status');
 if(!validDate(f.date))e.push('invalid feedback date');
 if(!Array.isArray(f.targets)||!f.targets.length)e.push('feedback needs target paths');
 return e;
}
export function initIssue(root,slug,title){
 if(!/^[a-z0-9][a-z0-9-]{1,70}$/.test(slug||''))throw Error('Use a lowercase slug, no paths');
 if(typeof title!=='string'||!title.trim()||title.includes('\n'))throw Error('Provide one nonempty title');
 const p=inside(root,'substack/issues/'+slug);if(fs.existsSync(p))throw Error('Issue exists; no files overwritten');
 fs.mkdirSync(p,{recursive:true});fs.mkdirSync(path.join(p,'images'));
 const meta={schema_version:1,id:slug,title:title.trim(),stage:'draft',audience:'beginners_and_builders',reader_job:'',cta:'',publication_url:null};
 const gates=Object.fromEntries(['facts','voice','visuals','proof','paste','mobile'].map(k=>[k,{status:'not_run',evidence:[],reviewer:null}]));
 save(path.join(p,'issue.json'),meta);save(path.join(p,'facts.json'),{schema_version:1,claims:[]});save(path.join(p,'ASSETS.json'),{schema_version:1,assets:[]});save(path.join(p,'QA.json'),{schema_version:1,reviews:gates});
 fs.writeFileSync(path.join(p,'BRIEF.md'),'# Reader brief\n\nReader job:\nPromise:\nEvidence and coverage:\nNative demand or editorial hypothesis:\nHeadline and alternate:\nUseful assets:\nRisks and limits:\n');
 fs.writeFileSync(path.join(p,'notes.md'),'# Actual user words and firsthand evidence\n\nNone supplied for this issue yet. Do not invent a personal story.\n');
 fs.writeFileSync(path.join(p,'issue.md'),'# '+title.trim()+'\n\n');
 fs.writeFileSync(path.join(p,'issue.txt'),title.trim()+'\n\n');
 fs.writeFileSync(path.join(p,'issue.html'),'<!doctype html><html lang="en"><meta charset="utf-8"><title>Draft</title><body><article></article></body></html>\n');
 fs.writeFileSync(path.join(p,'stats.md'),'# Results and ending\n\nNot published. No metrics supplied. Record actual dates, sources, windows and final ending here.\n');
 return p;
}
export function status(root){
 const learning=read(inside(root,'substack/LEARNING.json')),radar=read(inside(root,'substack/radar.json'));
 return {lane:'substack',writer:'Muhammad Shadab Shams',publication:'Shadab Do AI',profile:'substack/PROFILE.md',read_first:'substack/README.md',workflow:'.agent/workflows/substack.md',handoff:learning.current_handoff,confirmed_learning:learning.records.filter(r=>r.status==='confirmed').length,saved_signals:radar.signals.length,coverage:radar.coverage,examples:learning.examples,backlog:radar.backlog,no_live_fetch:true,no_publishing:true,mechanical_checks_are_not_editorial_approval:true};
}
export function cli(root,args){
 const cmd=args[0]||'status';const opt=k=>{const i=args.indexOf('--'+k);return i<0?null:args[i+1];};
 if(cmd==='status'){console.log(JSON.stringify(status(root),null,2));return;}
 if(cmd==='new'){console.log('Created draft only: '+path.relative(root,initIssue(root,args[1],opt('title'))));return;}
 if(cmd==='topics'){const j=read(inside(root,'substack/radar.json'));console.log(JSON.stringify({warning:'Saved observations, not live trend research. Read RESEARCH.md and collect current sources.',coverage:j.coverage,signals:j.signals,backlog:j.backlog},null,2));return;}
 if(['signal','feedback'].includes(cmd)){
  const file=opt('file');if(!file)throw Error('Provide --file with one JSON record');
  const entry=read(inside(root,file)),errors=cmd==='signal'?validateSignal(entry):validateFeedback(entry);if(errors.length)throw Error(errors.join('; '));
  if(cmd==='feedback')for(const t of entry.targets)inside(root,t);
  const target=inside(root,cmd==='signal'?'substack/radar.json':'substack/LEARNING.json'),j=read(target),key=cmd==='signal'?'signals':'records';
  if(j[key].some(v=>v.id===entry.id))throw Error('Record exists; no duplicate or silent overwrite');
  j[key].push(entry);j.updated_at=entry.captured_at||entry.date;save(target,j);
  console.log('Recorded '+cmd+' only. '+(cmd==='feedback'?'Apply confirmed durable changes to their scoped modules and examples; pending records change no rules.':'This does not establish trend popularity or fetch new data.'));return;
 }
 throw Error('Commands: status, topics, new <slug> --title "Title", signal --file record.json, feedback --file record.json');
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){try{cli(ROOT,process.argv.slice(2));}catch(e){console.error('FAIL '+e.message);process.exitCode=1;}}
