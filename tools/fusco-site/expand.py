from pathlib import Path
import re,json
from html import escape
from urllib.parse import urlencode,quote,urlsplit
from html.parser import HTMLParser
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parents[2]
dist=Path('dist')
domain='https://fuscoinsuranceny.com'
name='Fusco Insurance, Retirement $ Wealth Planning Services, Inc.'
topics={
 'Business coverage review':('Business insurance','What does your business do, and what coverage are you looking for?','business.html'),
 'Fleet & Cargo':('Fleet & cargo','What kind of vehicles or shipments, how many, and what service area? No VINs or driver details.','fleet-cargo.html'),
 'Property owners':('Property owners','What type of property, how many locations or units, and any vacancy?','property-owners.html'),
 'Contractors & Trades':('Contractors & trades','What trade, years in business, and any upcoming contract or renewal?','contractors.html'),
 'Home & Auto':('Home & auto','Home only, auto only, or a bundle?','personal.html'),
 'Life, Health & Benefits':('Life, health & benefits','Choose a general topic: life, disability, health, dental, Medigap, travel insurance, or employee benefits. No medical details.','life-health-benefits.html'),
 'Retirement & Pensions':('Retirement & pensions','Pension decision, old workplace plan, retirement income, or another topic? No balances or account numbers.','retirement.html'),
 'Business owner solutions':('Business owner protection','Buy-sell funding, key person, owner disability, benefits, or a business retirement plan?','business-owner-solutions.html'),
 'Commercial insurance':('Commercial liability & workers’ comp','What do you need: GL, package, property, workers’ compensation, or umbrella?','commercial-coverage.html'),
 'Marine & Boat':('Boat & marine','Recreational or commercial use? Approximate boat type and where it is kept?','marine-boat.html'),
 'Specialty Coverage':('Specialty business coverage','What should we review: professional liability, cyber, equipment, a bond, or something else?','specialty-business.html'),
 'Valuables & Classics':('Valuables & classic vehicles','What type of item or collection? No appraisal, serial number, or other documents yet.','valuables-classics.html'),
 'Employee Benefits':('Employee benefits','Approximate number of employees, work states, and benefits you want to review? No employee or health information.','employee-benefits.html'),
 'Workplace Plans':('Business retirement plans','Starting a plan or reviewing one? Approximate number of employees and preferred timing.','business-retirement-plans.html'),
}
def url(topic):return 'request.html?'+urlencode({'topic':topic})
def link(path,label):return f'<a href="{escape(path,quote=True)}">{escape(label)}</a>'
def button(path,label):return f'<a class="button gold" href="{escape(path,quote=True)}">{escape(label)}</a>'
def section(title, rows, altern=False):
 return f'<section class="band{" alt" if altern else ""}"><div class="wrap"><h2>{escape(title)}</h2><div class="servicegrid">'+''.join(f'<article><h3>{escape(t)}</h3><p class="detail">{escape(d)}</p>{link(u,l) if u else ""}</article>' for t,d,u,l in rows)+'</div></div></section>'
def row(t,d,u='',l=''):return t,d,u,l
def core(file,label,title,summary,parent,topic,rows,more):
 shell=(dist/'business-owner-solutions.html').read_text()
 lead=f'<section class="subhero"><div class="wrap"><a class="bread" href="{parent}">Back to {escape({"business.html":"Business Insurance","personal.html":"Personal Insurance","retirement.html":"Retirement & Pensions","life-health-benefits.html":"Life, Health & Benefits"}[parent])}</a><div class="eyebrow">{escape(label)}</div><h1>{escape(title)}</h1><p>{escape(summary)}</p>{button(url(topic),"Request a review")}</div></section>'
 end=f'<section class="band alt"><div class="wrap lower"><h2>What to tell us first</h2><p>{escape(more)}</p>{button(url(topic),"Start a short inquiry")}</div></section>'
 shell=re.sub(r'<title>.*?</title>',f'<title>{escape(label)} | {escape(name)}</title>',shell,count=1)
 return shell[:shell.index('<main')]+f'<main id="top">{lead}{section("What we can review",rows)}{end}</main>'+shell[shell.index('<footer>'):]
new={}
new['commercial-coverage.html']=core('','Commercial Liability, Property & Workers’ Comp','Build coverage around the business you run.','Whether you need one policy or a full review, start with your operations, location, and the date you need coverage. We’ll confirm which markets fit.','business.html','Commercial insurance',[
 row('General Liability & Businessowners Policies','Review what happens if someone is injured or property is damaged, and whether a combined property and liability policy fits.','https://tally.so/r/J1dyGK','Open the existing general liability application'),
 row('Commercial Property & Business Income','Review buildings, contents, and what it would take to keep the business running after a covered interruption.','property-owners.html','Explore property coverage'),
 row('Workers’ Compensation','Start with your work states, what employees do, and a general payroll estimate. If you already have an audit or a deadline, tell us.','premium-audit.html','See premium audit support'),
 row('Umbrella & Excess','Review where higher limits might help, what underlying policies are required, and where an excess policy may not follow underlying coverage.'),
 row('Commercial Auto','Keep business vehicles and hired or non-owned use in a separate conversation.','fleet-cargo.html','Explore fleet and cargo'),
 row('Professional Liability, Cyber & Bonds','These cover different risks and need different information.','specialty-business.html','Explore specialty coverages')],
 'Business type, ZIP, coverage you need, and your renewal or target date. Do not upload policy or employee records at first contact.')
new['marine-boat.html']=core('','Boat & Marine','Coverage starts with how the boat is used.','A recreational boat, a classic vessel, and a charter operation call for different reviews. Tell us what you own or operate, where it’s kept, and how it’s used.','personal.html','Marine & Boat',[
 row('Recreational Boats & Yachts','Review hull and liability needs, where you navigate, seasonal storage, and whether you tow the boat.'),
 row('Classic Boats','Discuss how the vessel is valued, stored, used, and maintained.'),
 row('Commercial Marine','Tell us if the operation is a charter, marina, repair shop, or other business. Commercial availability is confirmed separately.'),
 row('Cargo in Transit','Ask about goods shipped by water or combined truck and ocean movements. Cargo coverage is separate from boat insurance.','fleet-cargo.html','Explore cargo coverage')],
 'Approximate vessel type, location, recreational or business use and timing. Full specs, surveys or documents come later if needed.')
new['specialty-business.html']=core('','Specialty Business Coverage','When one standard policy isn’t enough.','Some risks are tied to what you advise, the equipment you move, your data, or a contract you signed. We’ll review which coverage or bond is worth pursuing.','business.html','Specialty Coverage',[
 row('Professional Liability / E&O','Describe the service you provide and where others rely on your work or advice.'),
 row('Cyber','Review what data or systems you depend on, along with whether a contract requires cyber coverage. Keep security credentials out of the inquiry.'),
 row('Inland Marine, Tools & Equipment','Review owned, rented, or mobile equipment, and materials in transit or at a jobsite. List broad equipment types first.'),
 row('Surety Bonds','Ask about license, permit, bid, performance, or payment bonds. A request does not guarantee bond placement.'),
 row('Action-Over & Contract Requirements','Discuss how an injury claim involving an employee or subcontractor might interact with policy language and a job contract. Your attorney handles legal interpretation.','contractors.html','Explore contractor coverage')],
 'Describe the business, what prompted the request, and any deadline. Bring contract language or item schedules later through an appropriate channel.')
new['valuables-classics.html']=core('','Classic Vehicles, Jewelry & Collectibles','Make sure the things you collect are covered the way you expect.','Start with what you own, where it is kept, and how it is used. We’ll discuss valuation, limitations, and whether separate coverage is worth exploring.','personal.html','Valuables & Classics',[
 row('Classic & Collector Vehicles','Review usage, storage, and how a loss would be valued. Everyday-use vehicles may need a different approach.'),
 row('Jewelry & Watches','Ask about items that may exceed policy limits or need coverage outside the home.'),
 row('Collectibles','Discuss the type of collection and whether itemized coverage, valuation records, or storage requirements apply.'),
 row('Classic Boats','Boats need a separate look at navigation, use, and storage.','marine-boat.html','Explore boat and marine insurance')],
 'Just the general category and what you want to protect. No inventory, appraisal, serial numbers, or home security details in the first inquiry.')
new['employee-benefits.html']=core('','Group & Voluntary Benefits','Benefits that work for your team.','Whether you are hiring your first employees or reviewing an existing package, start with your group size and your goals. Availability depends on the employer, state, and carrier.','life-health-benefits.html','Employee Benefits',[
 row('Group Life & Disability','Discuss what you want the employer to provide and where income or survivor protection fits.'),
 row('Voluntary Benefits','Compare which benefits employees may elect, what they cost, and how enrollment would work.'),
 row('Health & Dental','Ask what employer options are available and what participation or renewal details may be needed.'),
 row('Owners & Partners','Review key person, buy-sell funding and owner disability separately.','business-owner-solutions.html','Explore business owner protection')],
 'Tell us approximate employee count, work states, whether you have existing benefits, and your target start date. Do not send employee or health information.')
new['business-retirement-plans.html']=core('','Business Retirement Plans','Start or review a workplace retirement plan.','Start with why you want a plan, who it needs to serve, and what you already have in place. We’ll explain where we can help and when you need a plan provider or another licensed professional.','retirement.html','Workplace Plans',[
 row('SEP & Other Qualified Arrangements','Discuss business goals, employee eligibility questions, and what appropriate plan providers need to know.'),
 row('Nonqualified & Executive Benefits','Discuss executive retention or deferred compensation goals. Plan design and tax and legal review belong with appropriate professionals.'),
 row('Insurance-Based Business Planning','Ask about insurance options within the agency’s scope. Securities advice and transactions go to appropriately licensed professionals.'),
 row('Owner & Partner Protection','Review how a workplace plan fits alongside business-continuity and ownership planning.','business-owner-solutions.html','Explore business owner protection')],
 'Tell us approximate employee count, whether you already offer a plan, and what you want the plan to accomplish.')
old={p.name:p.read_text() for p in dist.glob('*.html')}
pages=old | new
home=pages['index.html']
home=home.replace('<main id="top">','<main id="top"><span id="how-we-can-help"></span>').replace('Start with the business you run.</h2>','Start with the business you run.</h2>').replace('<h2>Start with the business you run.</h2>','<h2 id="business-insurance">Start with the business you run.</h2>').replace('<h2>Protect the people and plans that matter.</h2>','<h2 id="personal-insurance">Protect the people and plans that matter.</h2>').replace('<h3>Life, Health &amp; Benefits</h3>','<h3 id="life">Life, Health &amp; Benefits</h3>').replace('<h3>Existing Client Service</h3>','<h3 id="existing-clients">Existing Client Service</h3>')
home=home.replace('</main>',section('Talk with your broker.',[
 row('Start with a short inquiry','Tell us what you want to protect. You do not need to fill out a full application to start.','request.html','Start a quote inquiry'),
 row('Prefer a conversation?','Speak with Michael about a new policy, upcoming renewal, or coverage question.','tel:+19292440744','Call (929) 244-0744'),
 row('Schedule a consultation','Select an appointment time for an insurance and retirement review.','https://scheduler.zoom.us/legacywiseadvisors/insurance-retirement-review','Book a consultation')],True).replace('<h2>','<h2 id="consultations">',1).replace('<h3>Start with a short inquiry','<h3 id="get-a-quote">Start with a short inquiry')+'</main>')
pages['index.html']=home
extra={
 'business.html':('Explore more business coverages.',[('commercial-coverage.html','Liability, property & workers’ comp'),('specialty-business.html','Professional liability, cyber, equipment & bonds'),('marine-boat.html','Commercial marine'),('employee-benefits.html','Group & voluntary benefits')]),
 'personal.html':('Boats, classics & valuables.',[('marine-boat.html','Boat, yacht & classic boat insurance'),('valuables-classics.html','Classic vehicles, jewelry & collectibles')]),
 'retirement.html':('Retirement plans for employers.',[('business-retirement-plans.html','SEP, qualified & nonqualified plans'),('https://scheduler.zoom.us/legacywiseadvisors/retirement-income-review','Book a retirement income consultation'),('https://tally.so/r/QoMGNp','Open the existing pension and retirement inquiry')]),
 'life-health-benefits.html':('Benefits for your employees.',[('employee-benefits.html','Group and voluntary benefits')]),
 'business-owner-solutions.html':('Keep exploring.',[('business-retirement-plans.html','Business retirement plans'),('employee-benefits.html','Employee benefits')]),
 'coverages.html':('Find a specific service.',[('commercial-coverage.html','Commercial packages, workers’ comp & excess'),('specialty-business.html','Specialty business coverage'),('marine-boat.html','Boat & marine'),('valuables-classics.html','Jewelry, collectibles & classics'),('employee-benefits.html','Group & voluntary benefits'),('business-retirement-plans.html','Business retirement plans')]),
 'client-service.html':('More ways to get help.',[('https://tally.so/r/Z9oqyv','Request an existing policy review'),('https://tally.so/r/PR6XLQ','Request agency help with loss runs'),('premium-audit.html','Request premium audit support'),('class-schedule.html','See defensive driving dates'),('newsroom.html','Visit our newsroom')])
}
for p,(title,items) in extra.items():
 pages[p]=pages[p].replace('</main>',f'<section class="band alt"><div class="wrap"><h2>{escape(title)}</h2><ul class="plainlist">'+''.join('<li>'+link(u,l)+'</li>' for u,l in items)+'</ul></div></section></main>')
import sys
preview='--preview' in sys.argv
options=''.join(f'<option value="{escape(k,quote=True)}">{escape(v[0])}</option>' for k,v in topics.items())
safe='Please don’t enter policy or account numbers, a Social Security number, medical information, driver records, or documents.'
note='Private preview. Try it with made-up details. This opens an email draft only if you choose to open it; nothing is sent by this site.' if preview else 'Start with a few details. We’ll let you know what’s needed for a quote or review. This page prepares an email; you review and send it from your email app.'
request_html=f'''<section class="subhero"><div class="wrap"><a class="bread" href="index.html">Home</a><div class="eyebrow">New insurance inquiries</div><h1>Start with a short request.</h1><p>{escape(note)}</p></div></section>
<section class="band"><div class="wrap split"><div><h2>Speak with Michael</h2><p>If you’d rather talk or don’t use an email app, call <a href="tel:+19292440744">(929) 244-0744</a> or <a href="https://scheduler.zoom.us/legacywiseadvisors/insurance-retirement-review">book an insurance consultation</a>.</p><h3>Already have a policy?</h3><p><a href="client-service.html">Go to Client Service</a> for claims, certificates, loss runs, audits, and policy changes.</p><h3>Ready for a full application?</h3><p><a href="fleet-cargo.html">Commercial auto</a> and <a href="commercial-coverage.html">general liability</a> have separate application paths. No coverage is bound by a web or email inquiry.</p></div>
<form class="form" id="quote"><h2>Prepare your inquiry</h2><label for="need">What do you need?</label><select id="need" required><option value="">Choose a topic</option>{options}</select>
<label for="applicant">Your name</label><input id="applicant" required autocomplete="name" maxlength="80">
<label for="zip">ZIP code for the risk or business</label><input id="zip" required autocomplete="postal-code" inputmode="numeric" pattern="[0-9]{{5}}" maxlength="5">
<label for="when">When do you need it?</label><select id="when"><option>Just exploring</option><option>Within 30 days</option><option>Within 60 days</option><option>More than 60 days out</option></select>
<label for="detail" id="detail-label">What would you like us to review? (optional)</label><p class="detail" id="detail-hint">{escape(safe)}</p><input id="detail" maxlength="200" aria-describedby="detail-hint">
<button class="button gold" id="prepare" type="submit" disabled>Prepare email</button> <a href="mailto:mfusco@fuscoinsuranceny.com">Email the agency directly</a>
<noscript><p>Use the direct email link or call.</p></noscript><div id="ready" hidden><p role="status">Your email is ready to open. Nothing has been sent yet.</p><a class="button" id="open-email" href="mailto:mfusco@fuscoinsuranceny.com">Open my email app</a></div>
</form></div></section>'''
hints={k:v[1] for k,v in topics.items()}
script=r'''const q=id=>document.getElementById(id);
const need=q('need'), form=q('quote'), ready=q('ready');
const hints=HINTS;
const topic=new URLSearchParams(location.search).get('topic');
if(Object.hasOwn(hints,topic)) need.value=topic;
function hint(){ q('detail-label').textContent=(Object.hasOwn(hints,need.value)?hints[need.value]:'What would you like us to review?')+' (optional)'; }
hint(); q('prepare').disabled=false;
form.addEventListener('input',()=>{hint();ready.hidden=true;});
form.addEventListener('submit',e=>{
 e.preventDefault();
 if(!Object.hasOwn(hints,need.value) || !form.reportValidity()) return;
 const fields=[['Name',q('applicant').value.trim()],['ZIP',q('zip').value],['Timing',q('when').value],['Overview',q('detail').value.trim()]].filter(p=>p[1]);
 const body=fields.map(p=>p.join(': ')).join('\r\n');
 q('open-email').href='mailto:mfusco@fuscoinsuranceny.com?subject='+encodeURIComponent('Coverage inquiry: '+need.value)+'&body='+encodeURIComponent(body);
 ready.hidden=false;q('open-email').focus();
});'''
script=script.replace('HINTS',json.dumps(hints,ensure_ascii=False))
original=pages['request.html']
pages['request.html']=original[:original.index('<main')]+f'<main id="top">{request_html}</main>'+original[original.index('<footer>'):original.index('<dialog')]+f'<script>{script}</script></body></html>'
descriptions={
'index.html':'Business and personal insurance in Staten Island. Work directly with independent broker Michael J. Fusco, licensed since 1989.',
'business.html':'Explore independent commercial insurance for fleet, property, contractors and business owners. Start with a short coverage inquiry.',
'fleet-cargo.html':'Commercial auto, delivery vans, box trucks, fleets, trucking and cargo. Start with vehicle count and operating area.',
'property-owners.html':'Insurance reviews for landlords, rental properties, apartment buildings and commercial property portfolios.',
'contractors.html':'Review liability, workers’ compensation, vehicles, equipment and contract coverage for your trade business.',
'personal.html':'A review of home and auto together or separately, plus flood, umbrella, specialty vehicles, boats and valuables.',
'life-health-benefits.html':'Ask about life insurance, disability, health, dental, travel insurance, Medigap or group and voluntary benefits.',
'retirement.html':'Discuss pensions, survivor income, insurance-based retirement income and questions about former workplace plans.',
'request.html':'Tell independent broker Michael J. Fusco what coverage you need and when, before filling out a full application.',
'client-service.html':'Find claims guidance, certificates, loss run and broker of record requests, policy service, DMV and defensive driving.',
'coverages.html':'Browse business, personal, life, health, benefits and retirement coverage paths in one directory.',
}
for p,s in pages.items():
 s=s.replace('src="fusco-logo.jpg"','src="assets/fusco-insurance-logo.jpg"')
 s=s.replace('<main id="top">','<a class="skip-link" href="#top">Skip to main content</a><main id="top" tabindex="-1">',1)
 s=s.replace('</head>','<style>.skip-link{position:absolute;left:.6rem;top:0;transform:translateY(-150%);z-index:1000;padding:.5rem .8rem;background:white;color:#17251b}.skip-link:focus{transform:translateY(0)}.form input{width:100%}:where(a,button,input,select):focus-visible{outline:3px solid #b77628;outline-offset:4px}[hidden]{display:none!important} @media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}</style></head>',1)
 s=s.replace('href="https://fuscoinsuranceny.com/#existing-clients"','href="premium-audit.html"').replace('Open existing policy services','See premium audit help')
 s=re.sub(r'href="https://fuscoinsuranceny\.com/([\w-]+\.html)"',r'href="\1"',s)
 s=s.replace('</footer>','<div class="wrap quick" style="padding-bottom:1rem"><a href="coverages.html">All Coverages</a><a href="client-service.html">Client Service</a><a href="newsroom.html">Newsroom</a><a href="mailto:mfusco@fuscoinsuranceny.com">Email the agency</a></div></footer>')
 s=re.sub(r'<meta name="robots"[^>]*>','',s,flags=re.I)
 desc=descriptions.get(p)
 if not desc:desc=next((escape(v[0])+' review with independent broker Michael J. Fusco.' for k,v in topics.items() if v[2]==p),'Independent coverage review with Michael J. Fusco in Staten Island.')
 s=re.sub(r'<meta name="description"[^>]*>','',s,flags=re.I)
 if not preview:
  s=re.sub(r'<div class="banner"><strong>Private design preview</strong>[^<]*</div>','',s,count=1)
  if p=='index.html':s=s.replace('<h3 id="existing-clients">','<span id="bor-signing-help"></span><h3 id="existing-clients">')
 if preview:
  ss={'current-carrier-loss-runs.html','report-a-claim.html','premium-audit.html','defensive-driving.html','dmv-services.html','class-schedule.html','newsroom.html'}
  for k in ss:s=s.replace(f'href="{k}"',f'href="{domain}/{k}"')
  s=s.replace('</head>',f'<meta name="description" content="{escape(desc,quote=True)}"><meta name="robots" content="noindex,nofollow"></head>',1)
 else:
  canonical=f'{domain}/'+('' if p=='index.html' else p)
  s=s.replace('</head>',f'<link rel="canonical" href="{canonical}"><meta name="description" content="{escape(desc,quote=True)}"><meta property="og:url" content="{canonical}"><meta property="og:type" content="website"><meta property="og:image" content="{domain}/assets/fusco-insurance-logo.jpg"></head>',1)
  if p=='index.html':
   schema={'@context':'https://schema.org','@type':'InsuranceAgency','name':name,'url':domain+'/', 'logo':domain+'/assets/fusco-insurance-logo.jpg','telephone':'+19292440744'}
   s=s.replace('</head>','<script type="application/ld+json">'+json.dumps(schema)+'</script></head>',1)
 dest=(dist if preview else root)
 (dest/p).write_text(s)
if preview:
 (dist/'assets').mkdir(exist_ok=True)
 (dist/'assets'/'fusco-insurance-logo.jpg').write_bytes((dist/'fusco-logo.jpg').read_bytes())
else:
 sitemap=root/'sitemap.xml'
 tree=ET.parse(sitemap); urlelem=tree.getroot()
 ns='http://www.sitemaps.org/schemas/sitemap/0.9'; ET.register_namespace('',ns)
 def tag(k):return '{'+ns+'}'+k
 known={el.text for el in urlelem.iter(tag('loc'))}
 for p in sorted(pages):
  if p=='index.html':continue
  loc=f'{domain}/{p}'
  if loc not in known:ET.SubElement(ET.SubElement(urlelem,tag('url')),tag('loc')).text=loc
 ET.indent(tree,'  ');tree.write(sitemap,encoding='utf-8',xml_declaration=True)
class Parse(HTMLParser):
 def __init__(self,s):super().__init__();self.ids=[];self.urls=[];self.feed(s)
 def handle_starttag(self,t,at):
  d=dict(at)
  if d.get('id'):self.ids.append(d['id'])
  self.urls.extend(d[k] for k in ('href','src') if d.get(k))
dest=dist if preview else root
for p in pages:
 item=Parse((dest/p).read_text())
 assert len(item.ids)==len(set(item.ids)),p
 for u in item.urls:
  x=urlsplit(u)
  if x.scheme or x.netloc:continue
  t=(dest/x.path) if x.path else (dest/p)
  assert t.exists(),(p,u)
  if x.fragment:
   assert x.fragment in Parse(t.read_text()).ids,(p,u)
print(('Preview' if preview else 'Release')+f': {len(pages)} pages; all local href/src, anchors, and unique IDs passed.')
