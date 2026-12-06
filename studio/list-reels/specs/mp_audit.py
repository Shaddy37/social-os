# Reel 180 AUDIT: build 6 agents once in Claude Code, any website gets a full audit report from one command. Agent map style (same as reel 175).
KW='AUDIT'; H0=1
SENT=["Build these six agents once, in Claude Code, and any website gets a full audit report, from one command.",
"First, the Crawler turns your pages into clean markdown.",
"The Speed Tester scores performance with Lighthouse.",
"The Accessibility Checker flags what people can't read or click.",
"The Link Checker finds the broken links.",
"The S_E_O Auditor runs a full S_E_O audit.",
"And the Report Writer turns it all into one P_D_F.",
"One command in.",
"One report out, ready to send to a client.",
"Comment Audit, and I'll send you the full setup."]
SCENES=[[0],[1],[2],[3],[4],[5],[6],[7],[8],[9]]; MINS=[0,4.6,4.4,4.6,4.2,4.4,4.6,1.7,3.2,0]
PH=["Build these [six agents] | once | in [Claude Code] | and [any website] | gets a full | [audit report] | from [one command]",
"First | the [Crawler] | turns your pages | into [clean markdown]",
"The [Speed Tester] | scores [performance] | with [Lighthouse]",
"The [Accessibility Checker] | flags what people | [can't read] | or [click]",
"The [Link Checker] | finds the | [broken links]",
"The [SEO Auditor] | runs a full | [SEO audit]",
"And the [Report Writer] | turns it all | into [one PDF]",
"[One command] in",
"[One report] out | ready to send | to [a client]",
"Comment [AUDIT] | and I'll send you | the [full setup]"]
AG=[
 dict(name='Crawler',short='Pages',col='#3B82F6',tool='Crawl4AI',owner='unclecode',stars=88564,jobs=['Open the site','Follow the links','Read each page','Clean the HTML','Save as markdown'],trig='turns',head='pages into clean text',demo='crawl',P=dict(cmd='crwl https://your-site.com -o markdown',pages=['/','/pricing','/features','/blog','/about','/contact'])),
 dict(name='Speed Tester',short='Speed',col='#F97316',tool='Lighthouse',owner='GoogleChrome',stars=31316,jobs=['Load the page','Measure speed','Score the basics','List slow parts','Speed report'],trig='scores',head='Lighthouse scores',demo='dials',P=dict(dials=[('Performance',64),('Accessibility',88),('Best Practices',92),('SEO',79)],foot='example scores')),
 dict(name='Accessibility Checker',short='Accessibility',col='#7C3AED',tool='Pa11y',owner='pa11y',stars=4608,jobs=['Load each page','Run the checks','Find the issues','Explain each one','Access report'],trig='flags',head='accessibility issues',demo='a11y',P=dict(issues=[('Low contrast','light grey text on white'),('No alt text','the image has no description'),('Unlabeled button','read aloud as just "button"')])),
 dict(name='Link Checker',short='Links',col='#DB2777',tool='lychee',owner='lycheeverse',stars=4183,jobs=['Collect the links','Check each one','Flag broken ones','Note redirects','Link report'],trig='finds',head='broken links, found',demo='links',P=dict(title='lychee https://your-site.com',rows=[('/pricing',200),('/blog/launch-post',200),('/docs/getting-started',404),('/about',200),('https://x.com/yourbrand',200)],sum='1 broken link · example')),
 dict(name='SEO Auditor',short='SEO',col='#0D9488',tool='Claude SEO',owner='AgriciDaniel',stars=34890,jobs=['Technical SEO','Content quality','Structured data','AI search (GEO)','SEO report'],trig='runs',head='a full SEO audit',demo='rules',P=dict(title='/seo audit https://your-site.com',start='wait',okl='pass',badl='to fix',waitl='checking',rows=[('Technical SEO',None,'ok'),('Content quality',None,'bad'),('Structured data',None,'bad'),('AI search (GEO)',None,'ok')])),
 dict(name='Report Writer',short='Report',col='#16A34A',tool='Typst',owner='typst',stars=57784,jobs=['Collect the results','Rank what matters','Write the summary','Lay out the pages','Export the PDF'],trig='turns',head='one PDF report',demo='report',P=dict(cmd='typst compile audit.typ',title='Website audit',sub='your-site.com',sections=[('Pages','#3B82F6'),('Speed','#F97316'),('Accessibility','#7C3AED'),('Links','#DB2777'),('SEO','#0D9488')],done='audit.pdf')),
]
MAP=dict(top='ANY WEBSITE · ONE COMMAND',tiles=['googlechrome','html5','markdown','lighthouse','github'],node=('Audit Lead','main agent · Claude Code'),left=('THE SITE','your-site.com','any public website'),right=('THE OUTPUT','audit.pdf','ready for a client'),
 app=('REPORT · YOU SEND IT ONCE','Website audit','your-site.com · 6 sections','Send','Sent'),sched=('REPORT SECTIONS','Done'),
 term=['$ /audit your-site.com','pages            crawled','speed            scored','links            checked','seo              audited','report           ready'],cal='AUDITS THIS MONTH',out='AUDITS PER WEEK',foot='BUILD ONCE  ·  ONE COMMAND  ·  ONE REPORT')
STICK=[('6 AGENTS',330,1010,-0.07,'six','ink'),('BUILD ONCE',720,1126,0.06,'once','v'),('1 COMMAND',540,1250,-0.04,'one','grad')]
FIN=[('final',7,8)]
FINAL=dict(cmd='/audit your-site.com',label='WEBSITE AUDIT',title='audit.pdf is ready',sub='your-site.com · 6 sections',btn='Send to client',done='Sent',foot='One command in. One report out.',clickw=(8,'send'),tcard=(8,'one'))
CTA=('Get the full setup','6 agents · 6 free tools · 1 command')
