from pathlib import Path
from html import escape
from html.parser import HTMLParser
from urllib.parse import quote,urlsplit
import re
root=Path('dist')
root.mkdir(exist_ok=True)
(root/'fusco-logo.jpg').write_bytes(Path('../../assets/fusco-insurance-logo.jpg').read_bytes())
s=Path('one-page.template').read_text()
head=s[:s.index('<header>')]
mast=s[s.index('<header>'):s.index('<main')]
foot=s[s.index('<footer>'):s.index('<dialog')]
hero=s[s.index('<section class="hero">'):s.index('<section class="band" id="business">')]
logo='Fusco Insurance, Retirement $ Wealth Planning Services, Inc.'
css="""<style>.subhero{background:var(--dark);color:var(--white);padding:3.6rem 0}.subhero h1{font:400 clamp(2.45rem,6vw,4.7rem)/1.06 Georgia,serif;margin:.5rem 0 .9rem;letter-spacing:-.035em;max-width:18ch}.subhero p{max-width:44rem;color:#e8eee8;font-size:1.1rem}.subhero .eyebrow{color:var(--accent)}.subhero .button{margin-top:.7rem}.bread{display:inline-block;margin-bottom:1.05rem;color:#e3eee6;font-size:.94rem}.nav-active{text-decoration:underline;text-underline-offset:.4em}.quick{display:flex;flex-wrap:wrap;gap:.6rem 1.35rem}.plainlist{list-style:none;padding:0}.plainlist li{border-top:1px solid var(--line);padding:.75rem 0}.lower{max-width:46rem}.servicegrid{display:grid;grid-template-columns:repeat(2,1fr);gap:1rem 2rem}.servicegrid article{border-top:1px solid var(--line);padding:.6rem 0}.detail{color:var(--muted)}@media(max-width:39rem){.subhero{padding:2.5rem 0}.servicegrid{grid-template-columns:1fr}}</style>"""
head=head.replace('</head>',css+'</head>')
nav={'#business':'business.html','#personal':'personal.html','#protection':'life-health-benefits.html','#retirement':'retirement.html','#service':'client-service.html','#top':'index.html'}
for a,b in nav.items(): mast=mast.replace(f'href="{a}"',f'href="{b}"')
def link(u,t):return f'<a href="{u}">{escape(t)}</a>'
def quoteurl(need):return 'request.html?topic='+quote(need,safe='')
def btn(u,t):return f'<a class="button gold" href="{u}">{escape(t)}</a>'
def intro(eyebrow,title,blurb,need=None,label='Request a coverage review',parent='index.html',parenttitle='Home'):
 return f'<section class="subhero"><div class="wrap"><a class="bread" href="{parent}">{escape(parenttitle)}</a><div class="eyebrow">{escape(eyebrow)}</div><h1>{escape(title)}</h1><p>{escape(blurb)}</p>{btn(quoteurl(need),label) if need else ""}</div></section>'
def section(title,blocks,blurb=None,alt=False):
 return f'<section class="band{" alt" if alt else ""}"><div class="wrap"><h2>{escape(title)}</h2>{f"<p class=lead>{escape(blurb)}</p>" if blurb else ""}<div class="servicegrid">' + ''.join(f'<article><h3>{escape(h)}</h3><p class="detail">{escape(d)}</p>{link(u,l) if u else ""}</article>' for h,d,u,l in blocks)+'</div></div></section>'
def close(title,copy,need,lab='Request a coverage review'):
 return f'<section class="band alt"><div class="wrap lower"><h2>{escape(title)}</h2><p>{escape(copy)}</p><a class="button" href="{quoteurl(need)}">{escape(lab)}</a></div></section>'
def write(name,title,body,tail=''):
 mh=mast.replace(f'href="{name}"',f'class="nav-active" aria-current="page" href="{name}"',1) if name!='index.html' else mast
 h=re.sub(r'<title>.*?</title>',f'<title>{escape(title)} | {escape(logo)}</title>',head,count=1)
 (root/name).write_text(h+mh+'<main id="top">'+body+'</main>'+foot+tail+'</body></html>')
def row(h,d,u='',l=''):return h,d,u,l
business=[
 row('Fleet & Cargo','Work vehicles, local and regional fleets, trucking, and cargo exposures.','fleet-cargo.html','Explore Fleet & Cargo'),
 row('Property Owners','Landlord coverage, apartments, commercial properties, and portfolios.','property-owners.html','Explore Property Owners'),
 row('Contractors & Trades','Coverage for your crew, equipment, vehicles, and job contract requirements.','contractors.html','Explore Contractors & Trades'),
 row('Business Owner & Partner Solutions','Buy-sell funding, key person, owner disability, and retirement plan conversations.','business-owner-solutions.html','Explore Business Owner Solutions')]
hero=hero.replace('class="button gold preset" data-need="Business coverage review" href="#start"',f'class="button gold" href="{quoteurl("Business coverage review")}"').replace('href="#coverages"','href="coverages.html"')
write('index.html','Home',hero+section('Start with the business you run.',business,'Get help with one policy or review how several policies work together.')+section('Protect the people and plans that matter.',[
 row('Personal Insurance','Review home and auto together, or start with the one policy you need.','personal.html','Explore personal insurance'),
 row('Life, Health & Benefits','Individual and family protection, income protection, and employee benefits.','life-health-benefits.html','Explore protection options'),
 row('Retirement & Pensions','Understand pension decisions, former employer accounts, and insurance-based retirement income.','retirement.html','Explore retirement planning'),
 row('Existing Client Service','Claims, certificates, loss runs, policy reviews, and Broker of Record.','client-service.html','Go to Client Service')],alt=True))
write('business.html','Business Insurance',intro('Commercial insurance','Insurance for the business you run.','Tell us what you do, where you operate, and when coverage is needed. We will review your risk and the markets available for it.','Business coverage review')+section('Explore by industry or need.',business)+section('Explore by coverage.',[
 row('Packages, Liability & Property','Businessowners and commercial packages, general liability, umbrella and excess, commercial property, and business income.'),
 row('Employees, Vehicles & Equipment','Workers’ compensation, commercial auto, hired and non-owned auto inquiries, inland marine, and tools and equipment.'),
 row('Professional & Specialty Risks','Ask about professional liability, cyber, surety bonds, and coverage for marine operations. Availability is reviewed case by case.','coverages.html','See the coverage directory')],alt=True))
write('fleet-cargo.html','Fleet & Cargo',intro('Business Insurance / Transportation','Protect your vehicles and the goods you move.','From work vans and box trucks to established fleets, tell us how you operate. We will help distinguish auto, physical damage, and the cargo risk you’re responsible for.','Fleet & Cargo','Request a fleet review','business.html','Business Insurance')+section('What we review.',[
 row('Commercial Auto','Vehicle use, liability, physical damage, operating territory, and whether hired or non-owned vehicles are involved.'),
 row('Trucking','Vehicle count, fleet operations, commodities, and renewal timing. Local and regional operations often need different markets from long-haul fleets.'),
 row('Cargo','Motor truck cargo for goods you haul, or separate cargo coverage for goods your business owns or ships.'),
 row('Ready to Apply?','If you know what you need and have the application details ready, use the existing commercial auto application.','https://tally.so/r/pedgNq','Open the commercial auto application')])+close('Start with a few details.','Tell us your approximate vehicle count, operating radius, and timing. We’ll discuss the next step before asking for driver or vehicle records.','Fleet & Cargo','Request a fleet review'))
write('property-owners.html','Property Owners',intro('Business Insurance / Property Owners','One building or a portfolio.','Landlords and property owners can start with location, unit count, occupancy, and renewal timing. For a multi-building portfolio, you can begin without re-entering every address.','Property owners','Request a property review','business.html','Business Insurance')+section('Property questions worth reviewing.',[
 row('Landlords & Rental Property','Review building coverage, landlord liability, and loss of rental income. Tell us if there is vacancy, active renovation, or short-term occupancy.'),
 row('Apartments & Portfolios','Review the schedule of buildings and whether values, deductibles, and limits make sense across the portfolio.'),
 row('Commercial Real Estate','Discuss business income, property and premises liability, and requirements from lenders or leases.'),
 row('Bring to the Review','Have a declarations page and any renewal or lender requirements handy. Full documents come later through a secure process.')])+close('What property are you protecting?','One quick conversation can identify what we need before approaching a market.','Property owners','Request a property review'))
write('contractors.html','Contractors & Trades',intro('Business Insurance / Contractors','Coverage for the crew, the equipment, and the contract.','For established trade businesses planning a renewal or taking on new work, review how liability, workers’ compensation, and equipment coverage fit together. Newer businesses can request a review too.','Contractors & Trades','Request a contractor review','business.html','Business Insurance')+section('Start with how you actually work.',[
 row('Liability & Contract Requirements','Share what work you do, where you work, and whether your contracts require action-over or other specific terms. We’ll review the actual requirements and wording.'),
 row('Workers’ Compensation & Subcontractors','Tell us about your payroll, crews, subcontractors, and any upcoming carrier audit.'),
 row('Vehicles, Tools & Equipment','Review work vehicles, mobile tools, and equipment that travels between jobsites.'),
 row('Straightforward General Liability Request','If you already know what you need and are ready to apply, use the current liability intake.','https://tally.so/r/J1dyGK','Start the existing liability intake')])+close('Prepare before your policy renews.','Tell us your trade, years in business, whether coverage is active, and when you need the new policy.','Contractors & Trades','Request a contractor review'))
write('personal.html','Personal Insurance',intro('Personal insurance','Protect your home, vehicles, and valuables.','We can look at home and auto together, or start with one policy. The review is about coverage you can count on at a price that fits, not simply finding the lowest number.','Home & Auto','Request a personal coverage review')+section('Find your starting point.',[
 row('Home & Auto','A bundle review is a good starting point. If you need auto only, ask what is available.','https://tally.so/r/1Wkjyp','Open the existing homeowners intake'),
 row('Condo, Renters & Flood','Options for where you live and what you own, including separate flood inquiries.','https://tally.so/r/DqKLER','Open the existing flood inquiry'),
 row('Umbrella & Specialty','Ask about extra personal liability, recreational boats, yachts, classic vehicles, jewelry, and collectibles.','https://tally.so/r/7XbQOP','Open the existing umbrella inquiry'),
 row('Auto Only','For a standalone vehicle question, start with your ZIP and coverage timing.','https://tally.so/r/Eq5bVL','Open the existing personal auto request')]))
write('life-health-benefits.html','Life, Health & Benefits',intro('Life, health & benefits','Protect the people who depend on you.','Start with what needs to keep going if an income stops, a family member dies, or an employee needs help. We’ll confirm which options are available.','Life, Health & Benefits','Discuss protection options')+section('What we can discuss.',[
 row('Life & Disability','Family and survivor income, life policy reviews, and disability income protection.'),
 row('Health, Dental & Travel','Ask about individual health, dental, and travel insurance. Availability depends on your situation and the market.'),
 row('Medicare Supplement Inquiries','Discuss Original Medicare timing or ask whether a Medigap review is available. This is not an enrollment path.'),
 row('Group & Voluntary Benefits','Explore group life, disability, and voluntary benefits for eligible employers. Owner and partner needs are reviewed separately.','business-owner-solutions.html','Explore Business Owner Solutions')]))
write('business-owner-solutions.html','Business Owner & Partner Solutions',intro('Business insurance / owners and partners','Protect the business beyond the next renewal.','Plan for a partner’s death or disability, a key person’s absence, and the benefits or retirement options owners and employees need.','Business owner solutions','Discuss business owner protection','business.html','Business Insurance')+section('Decisions we can help you review.',[
 row('Buy-Sell Funding','Discuss insurance to help fund an existing or proposed buy-sell agreement. Your attorney prepares the agreement.'),
 row('Key Person & Partner Protection','Discuss life insurance for key people and disability coverage for owners or partners, including business overhead needs.'),
 row('Qualified & Nonqualified Plans','Review insurance-based options and discuss SEP or other workplace retirement arrangements. Refer plan administration, tax, and securities work to appropriate professionals.','retirement.html','Explore Retirement & Pensions')]))
write('retirement.html','Retirement & Pensions',intro('Retirement & pensions','Understand your choices before you decide.','Bring your pension questions, old plan information, or retirement income goals. Learn which insurance-based options are worth reviewing and when a referral is appropriate.','Retirement & Pensions','Request a retirement discussion')+section('Common decisions.',[
 row('Pension Elections & Survivor Income','Review payout choices, survivor benefits, and whether a pension maximization approach is worth considering for you.'),
 row('Former Employer Accounts','Discuss questions about a former employer’s 401(k), 403(b), 457 plan, or federal TSP. Securities recommendations go to an appropriately licensed professional.'),
 row('Fixed Annuities & Retirement Income','Review available fixed annuity options and compare access, surrender terms, and income features. Fixed annuities are insurance contracts, not bank deposits, and are not FDIC insured.'),
 row('Social Security Timing','Discuss how timing fits together with pensions and other income. Tax and legal decisions are handled separately by the appropriate professionals.')]))
write('coverages.html','Coverage Directory',intro('Coverage directory','Find the coverage you came for.','Choose a category and see specific coverage paths. Availability depends on your state, operations, and carrier requirements.')+section('Business and specialty coverage.',business+[
 row('Liability, Property & Specialty','General liability, BOP, commercial property, business income, umbrella and excess, professional liability, cyber, surety, and commercial marine inquiries.','business.html','See business coverage'),
 row('Fleet, Cargo & Equipment','Commercial auto, trucking, motor truck cargo, shipper cargo, and tools and equipment or inland marine inquiries.','fleet-cargo.html','See transportation coverage')])+section('Personal, family, and retirement.',[
 row('Personal Insurance','Auto, homeowners, condo, renters, flood, umbrella, recreational boats, classic vehicles, jewelry and collectibles.','personal.html','See personal coverage'),
 row('Life, Health & Benefits','Life, disability, health, dental, Medigap inquiries, travel insurance, and employee and voluntary benefits.','life-health-benefits.html','See life, health and benefits'),
 row('Retirement & Pensions','Pensions, former employer plans, Social Security timing, fixed annuities, and insurance-based retirement income.','retirement.html','See retirement services')],alt=True))
write('client-service.html','Client Service',intro('Existing client service','Help after your policy starts.','Use the right path to report a claim, request a document, or ask about a change. A request does not change your policy or bind new coverage.')+section('Choose what you need.',[
 row('Report a Claim','Contact your carrier’s claims department first so it can open and record the claim.','https://fuscoinsuranceny.com/report-a-claim.html','See claims guidance'),
 row('Certificate of Insurance','Request a certificate for an existing policy.','https://tally.so/r/ArdqMW','Open the existing certificate request'),
 row('Request Carrier Loss Runs','Prepare a request for loss history from inception to date.','https://fuscoinsuranceny.com/current-carrier-loss-runs.html','Open the loss run request'),
 row('Broker of Record','The signer enters their own name and email. The carrier’s name goes in a separate field; a carrier email is not needed.','https://www.jotform.com/sign/263450338539058/invite/01m9mbtrtn882a8042f64ae71a','Open the existing Broker of Record form'),
 row('Policy Review & Audit Support','Review a policy change or ask about premium audit support.','https://fuscoinsuranceny.com/#existing-clients','Open existing policy services'),
 row('DMV & Defensive Driving','Access New York DMV services or ask about defensive driving courses.','https://fuscoinsuranceny.com/defensive-driving.html','See defensive driving options'),
 row('NYS DMV Services','Find information about eligible New York DMV transactions.','https://fuscoinsuranceny.com/dmv-services.html','See NY DMV services')]))
qs=s[s.index('<section class="band" id="start">'):s.index('<section class="band alt" id="service">')]
qs=qs.replace('<label for="when">','<label for="demo-name">Sample name (optional)</label><input id="demo-name" placeholder="Example: Taylor Example" maxlength="60" autocomplete="off"><label for="when">')
tail=s[s.index('<dialog'):s.index('</body>')]
tail=tail.replace("by('need').addEventListener('change',update);","const incoming = new URLSearchParams(location.search).get('topic');\nif ([...by('need').options].some(o=>o.value===incoming)) {by('need').value=incoming;update();}\nby('need').addEventListener('change',update);")
write('request.html','Request a Review',intro('Start here','Ask for a coverage review.','Start with a few details. This demo lets you see the next step without contacting the agency or saving anything.')+qs,tail)
class Check(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.refs=[]
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  self.refs.extend(a[k] for k in ('href','src') if k in a)
for p in sorted(root.glob('*.html')):
 c=Check();c.feed(p.read_text());assert len(c.ids)==len(set(c.ids)),p
 for u in c.refs:
  x=urlsplit(u)
  if x.scheme or x.netloc:continue
  if x.path:assert (root/x.path).exists(),(p,u)
  elif x.fragment:assert x.fragment in c.ids,(p,u)
print(f'Validated links and unique IDs across {len(list(root.glob("*.html")))} pages.')
