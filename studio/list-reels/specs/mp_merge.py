# Reel 178 MERGE: build 6 agents once in Claude Code, every pull request gets checked before you open it. Agent map style (same as reel 175).
KW='MERGE'; H0=1
SENT=["Build these six agents once, in Claude Code, and every pull request gets checked before you even open it.",
"First, the Tester runs your app in a real browser, and screenshots what breaks.",
"The Linter formats the code, and fixes the small stuff.",
"The Security Scanner reads every line for risky code.",
"The Secret Hunter catches the A_P_I key you almost pushed.",
"The Dependency Checker flags packages with known holes.",
"And the Reviewer leaves comments, right on the pull request.",
"Six green checks, all from free tools on GitHub.",
"You press merge, once.",
"Comment Merge, and I'll send you the full setup."]
SCENES=[[0],[1],[2],[3],[4],[5],[6],[7],[8],[9]]; MINS=[0,5.0,4.4,4.4,4.4,4.4,4.6,3.0,2.4,0]
PH=["Build these [six agents] | once | in [Claude Code] | and every | [pull request] | gets checked | before you | [even open it]",
"First | the [Tester] | runs your app | in a [real browser] | and [screenshots] | what breaks",
"The [Linter] | [formats] the code | and fixes | the [small stuff]",
"The [Security Scanner] | reads [every line] | for [risky code]",
"The [Secret Hunter] | catches the | [API key] | you almost pushed",
"The [Dependency Checker] | flags packages | with [known holes]",
"And the [Reviewer] | leaves [comments] | right on the | [pull request]",
"[Six green checks] | all from | [free tools] | on [GitHub]",
"You press | [merge] | [once]",
"Comment [MERGE] | and I'll send you | the [full setup]"]
AG=[
 dict(name='Tester',short='Tester',col='#3B82F6',tool='Playwright',owner='microsoft',stars=101949,jobs=['Start the app','Open a browser','Click through','Screenshot fails','Test report'],trig='runs',head='real browser tests',demo='tests',P=dict(url='localhost:3000',tests=[('home loads',True),('login works',True),('add to cart',True),('checkout',False),('search',True)])),
 dict(name='Linter',short='Linter',col='#F97316',tool='Biome',owner='biomejs',stars=26374,jobs=['Read the diff','Format files','Lint rules','Safe fixes','Lint report'],trig='formats',head='clean, formatted code',demo='format',P=dict(title='cart.ts · example',lines=[(0,0,'export function total(items){','export function total(items) {'),(3,1,'let sum=0','let sum = 0;'),(0,1,'for(const i of items){','for (const i of items) {'),(4,2,'sum+=i.price*i.qty','sum += i.price * i.qty;'),(2,1,'}','}'),(3,1,'return sum','return sum;'),(1,0,'}','}')],chips=['formatted','small fixes applied'])),
 dict(name='Security Scanner',short='Security',col='#7C3AED',tool='Semgrep',owner='semgrep',stars=18217,jobs=['Load the rules','Scan every file','Rank findings','Explain the risk','Security report'],trig='reads',head='risky code, flagged',demo='codeflag',P=dict(title='orders.py · example',dark=False,lines=['def find_order(order_id):','    q = "SELECT * FROM orders"','    q += " WHERE id = " + order_id','    return db.execute(q)'],bad=2,find='Possible SQL injection',sub='example finding: user input goes into the query')),
 dict(name='Secret Hunter',short='Secrets',col='#DB2777',tool='Gitleaks',owner='gitleaks',stars=31594,jobs=['Read the commits','Match key patterns','Check new files','Block the push','Secrets report'],trig='catches',head='no leaked keys',demo='secret',P=dict(title='git diff · example',lines=[('+','import Stripe from "stripe";'),('+',('const key = "','sk_live_51Hx9aQ2mTz','";')),('+','const stripe = new Stripe(key);'),(' ','export default stripe;')],bad=1,tag='looks like an API key',stamp='PUSH BLOCKED')),
 dict(name='Dependency Checker',short='Dependencies',col='#0D9488',tool='OSV-Scanner',owner='google',stars=11717,jobs=['Read lockfiles','Look up packages','Flag known issues','Suggest a safe version','Dependency report'],trig='flags',head='safe packages',demo='deps',P=dict(title='package.json · example',rows=[('ui-kit','3.2.0',None),('http-client','1.4.1',None),('img-tools','2.0.3','2.0.9'),('date-utils','5.1.0',None),('auth-lib','4.8.2',None)])),
 dict(name='Reviewer',short='Reviewer',col='#16A34A',tool='Claude Code Action',tshort='Code Action',owner='anthropics',stars=10221,jobs=['Read the diff','Check the logic','Suggest changes','Comment on the PR','Summary'],trig='leaves',head='a review on the PR',demo='review',P=dict(title='Pull request #128 · Files changed',lines=[(' ','function applyCoupon(cart, code) {'),('-','  cart.total -= code.amount;'),('+','  cart.total = cart.total - code.amount;'),(' ','  return cart;'),(' ','}')],comment=['This can go below zero.','Clamp the total at 0 before returning.'])),
]
MAP=dict(top='EVERY PULL REQUEST · EVERY PUSH',tiles=['github','git','react','html5','markdown'],node=('Release Manager','main agent · Claude Code'),left=('YOUR REPO','main branch','protected · needs 6 checks'),right=('YOUR RULES','CLAUDE.md','what good code looks like'),
 app=('PULL REQUEST #128 · YOU MERGE ONCE','Add checkout flow','14 files changed · 6 checks','Merge','Merged'),sched=('CHECKS ON THIS PR','Passed'),
 term=['$ crew status --pr 128','tests            passed','lint             passed','security         passed','secrets          passed','waiting on you   merge'],cal='PRS CHECKED THIS MONTH',out='MERGED PER WEEK',foot='BUILD ONCE  ·  RUNS ON EVERY PR  ·  YOU MERGE')
STICK=[('6 AGENTS',330,1010,-0.07,'six','ink'),('BUILD ONCE',720,1126,0.06,'once','v'),('EVERY PR CHECKED',540,1250,-0.04,'checked','grad')]
FIN=[('tools',7,7),('final',8,8)]
FINAL=dict(label='PULL REQUEST #128',title='Ready to merge',sub='6 of 6 checks passed · 14 files changed',btn='Merge pull request',done='Merged',foot='One click. The agents did the rest.',clickw=(8,'merge'))
CTA=('Get the full setup','6 agents · 6 free tools · 1 merge')
