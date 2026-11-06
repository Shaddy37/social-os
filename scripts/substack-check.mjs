// Mechanical checks only. A pass cannot certify factual truth or human voice.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {ROOT,inside,read,validDate,validURL} from './substack.mjs';
export function checkIssue(root,rel,{release=false}={}){
 const errors=[],warnings=[];const fail=s=>errors.push(s);const warn=s=>warnings.push(s);const gate=(s)=>release?fail(s):warn(s);
 let dir;try{dir=inside(root,rel);}catch(e){return {errors:[e.message],warnings,ready:false};}
 const base=inside(root,'substack/issues');if(!dir.startsWith(base+path.sep))return {errors:['Issue must be inside substack/issues/'],warnings,ready:false};
 const load=name=>{try{return read(inside(root,path.relative(root,path.join(dir,name))));}catch(e){fail(name+': missing or invalid JSON');return null;}};
 const m=load('issue.json');if(!m){fail('Legacy MVP folders are not silently migrated. Keep original QA and scaffold new issues with the new schema.');return {errors,warnings,ready:false};}
 const facts=load('facts.json'),assets=load('ASSETS.json'),qa=load('QA.json');let rules;try{rules=read(inside(root,'brand/rules.json'));}catch{fail('Shared brand/rules.json unavailable; no fallback banned list');rules={};}
 let text='';try{text=fs.readFileSync(inside(root,path.relative(root,path.join(dir,'issue.md'))),'utf8');}catch{fail('issue.md missing');}
 for(const n of ['BRIEF.md','notes.md','issue.html','issue.txt','stats.md'])if(!fs.existsSync(inside(root,path.relative(root,path.join(dir,n)))))fail(n+' missing');
 if(m.schema_version!==1)fail('Unsupported issue schema');
 if(!m.id||!m.title?.trim()||!m.audience||!m.reader_job?.trim())fail('issue.json needs id, title, audience and reader_job');
 if((text.split('\n')[0]||'').replace(/^#\s*/,'').trim()!==m.title)fail('Title differs from issue.json');
 if(text.replace(/^#.*\n/,'').trim().length<80)fail('Article body is empty or only a stub');
 if(!m.cta?.trim())gate('Ending not recorded in issue.json.cta');
 const prose=text.replace(/```[\s\S]*?```/g,'').replace(/https?:\/\/[^\s)]+/g,'').replace(/`[^`]*`/g,'');const normalized=prose.toLowerCase().replace(/[’‘]/g,"'");
 for(const c of rules.banned_characters||[])if(prose.includes(c))fail('Authored prose contains a banned dash/character');
 for(const w of rules.banned_words||[]){const re=new RegExp('\\b'+w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'\\b','i');if(re.test(normalized))fail('Banned word: '+w);}
 for(const p of [...(rules.banned_phrases||[]),...(rules.banned_claims||[])])if(normalized.includes(p.toLowerCase().replace(/[’‘]/g,"'")))fail('Banned phrase or claim: '+p);
 for(const p of rules.banned_patterns||[])if(new RegExp(p,'i').test(normalized))fail('Banned writing pattern');
 if(!Array.isArray(facts?.claims))fail('facts.json needs a claims array');
 const claims=Array.isArray(facts?.claims)?facts.claims:[],ids=new Set();
 function evidenceOK(e){if(validURL(e))return true;try{return typeof e==='string'&&fs.existsSync(inside(root,e))&&fs.statSync(inside(root,e)).isFile();}catch{return false;}}
 for(const f of claims){
  if(!f.id||ids.has(f.id)||!f.claim?.trim())fail('Claim needs unique id and text');ids.add(f.id);
  if(!['external','firsthand','user_statement','design','derived'].includes(f.kind))fail('Invalid claim kind: '+f.id);
  if(f.kind!=='design'&&(!evidenceOK(f.source)||!validDate(f.checked)))fail('Claim '+f.id+' needs dated source evidence');
  if(f.kind==='derived'&&(!f.calculation||!Array.isArray(f.input_claim_ids)||!f.input_claim_ids.length))fail('Derived claim needs calculation and input claim IDs');
  if(!['pending','verified'].includes(f.review))fail('Claim review status missing: '+f.id);
  if(f.review!=='verified')gate('Claim not reviewed: '+f.id);
  if(!Array.isArray(f.values))fail('Claim '+f.id+' needs values array (empty when nonnumeric)');
 }
 for(const f of claims)for(const id of f.input_claim_ids||[])if(!ids.has(id))fail('Derived input claim missing: '+id);
 const numeric=prose.replace(/^\s*\d+\.\s+/gm,'').replace(/^#{1,6}\s+\d+[.)]?\s*/gm,'');
 const values=new Set(claims.flatMap(f=>f.values||[]).map(String));
 for(const n of new Set(numeric.match(/\b\d[\d,]*(?:\.\d+)?(?:%|\+)?/g)||[]))if(!values.has(n))gate('Numeric literal lacks claim/design record: '+n);
 if(/\bi (?:tested|built|shipped|ran|measured|spent|saved)\b/i.test(prose)){
  const ok=claims.some(f=>f.kind==='firsthand'&&f.review==='verified'&&evidenceOK(f.source));if(!ok)fail('Firsthand wording has no verified firsthand record');
  if(qa?.reviews?.proof?.status!=='passed')gate('Firsthand wording needs actual proof review');
 }
 let learning;try{learning=read(inside(root,'substack/LEARNING.json'));}catch{fail('LEARNING.json unavailable');learning={};}
 const norm=s=>(s||'').toLowerCase().replace(/[’‘]/g,"'").replace(/[^a-z0-9]+/g,' ').trim();
 const ending=norm(m.cta);
 if(ending){
  for(const old of learning.cta_history||[])if(old.issue!==m.id&&norm(old.text)===ending)fail('Ending repeats recorded previous CTA');
  if(!norm(text).includes(ending))gate('Recorded ending not found in article');
  for(const f of fs.readdirSync(base,{withFileTypes:true}).filter(x=>x.isDirectory()&&x.name!==path.basename(dir))){
   try{const old=read(path.join(base,f.name,'issue.json'));if(old.id!==m.id&&old.cta&&norm(old.cta)===ending)fail('Ending repeats issue '+old.id);}catch{}
  }
 }
 const list=Array.isArray(assets?.assets)?assets.assets:[];if(!Array.isArray(assets?.assets))fail('ASSETS.json needs assets array');
 const manifest=new Set();
 for(const a of list){
  if(!a.id||!a.file||!a.kind||!a.purpose||!a.placement||!a.alt||!a.caption||!a.source_file)fail('Asset needs id/file/kind/purpose/placement/alt/caption/source_file');
  if(manifest.has(a.file))fail('Duplicate asset file');manifest.add(a.file);
  for(const p of [a.file,a.source_file])if(p)try{if(!fs.existsSync(inside(root,path.relative(root,path.join(dir,p)))))fail('Asset file missing: '+p);}catch{fail('Unsafe asset path: '+p);}
  if(!['observed','illustrative','generated_editorial'].includes(a.provenance?.type)||!a.provenance?.source)fail('Asset provenance missing');
  if(a.kind==='screenshot'&&(a.provenance?.type!=='observed'||!validDate(a.provenance?.captured_at)||!evidenceOK(a.provenance?.source)))fail('Screenshot needs actual observed source and capture date');
  if(a.checks?.visual?.status!=='passed')gate('Asset visual check not run: '+a.id);
 }
 for(const match of text.matchAll(/!\[([^\]]*)\]\(([^)]+)\)/g)){
  const[,alt,file]=match;if(!alt.trim())fail('Image alt text empty');if(!manifest.has(file))fail('Image lacks asset record: '+file);
 }
 for(const k of ['facts','voice','visuals','proof','paste','mobile']){
  const g=qa?.reviews?.[k];if(!g||!['not_run','pending','passed','failed','not_applicable'].includes(g.status)){fail('Invalid/missing review gate: '+k);continue;}
  if(g.status==='failed')gate('Review failed: '+k);
  if(['passed','not_applicable'].includes(g.status)){
   if(!Array.isArray(g.evidence)||!g.evidence.length||!g.evidence.every(evidenceOK)||!g.reviewer)fail('Claimed review '+k+' needs reviewer and resolvable evidence');
   if(g.status==='not_applicable'&&!g.reason)fail('Not-applicable review needs reason: '+k);
  }else if(g.status!=='failed')gate('Review not completed: '+k);
 }
 return {stage:release?'release_review':'draft',errors:[...new Set(errors)],warnings:[...new Set(warnings)],ready:release&&errors.length===0,meaning:release&&errors.length===0?'READY_FOR_SHADAB_REVIEW_NOT_PUBLICATION':'NOT_RELEASE_READY',limits:'Checks structure and declared evidence, not factual truth, source correctness or personal voice.'};
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 try{const rel=process.argv[2];if(!rel)throw Error('Provide substack/issues/<slug>');const r=checkIssue(ROOT,rel,{release:process.argv.includes('--release')});console.log(JSON.stringify(r,null,2));process.exitCode=r.errors.length?1:0;}catch(e){console.error('FAIL '+e.message);process.exitCode=1;}
}
