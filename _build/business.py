"""Start a business: a step-by-step section on Earth Rules, plus a plan builder that runs in the browser.
Asked for by the owner (Travis Vought, December 6, 2026): "a guide for people trying to start a business, like the things
they actually need to understand and how they need what they need, like formation documents, organizational documents,
agreements, how it's operated, how it's funded, their value proposition ... along with like a tailored business strategy
... built in and automated and super simple for anyone who wanted to try to start their own business."
Replaces the single business.html page (removed; 404.html sends its old address here). Eight parts in the order a founder needs them, a nonprofit
path, and builder.html, which turns a few answers into a checklist, a one-page plan, the break-even math and starter
drafts of the key agreements. The builder runs in assets/business-builder.js: nothing typed is saved or sent.
Every number rests on a source below, read on CHECKED from its own site. State filing offices live in
_build/business_states.json; .github/workflows/business-links.yml checks them and every outside link monthly.
No partners are listed. Imported by build.py. The hub sits in the Money region."""

import json
import os

DIR = "business"
HUB = f"{DIR}/index.html"
CHECKED = "December 6, 2026"
KICKER = "EARTH RULES · START A BUSINESS"

PAGES = [
    ("value", "chat_q", "Your value", "Who it's for and why they'd pay"),
    ("plan", "chart", "Plan and price", "One page, real prices, break-even"),
    ("structure", "sliders", "Pick a structure", "LLC, sole owner, corporation and more"),
    ("formation", "idcard", "Make it official", "Name, state filing, EIN, licenses"),
    ("documents", "document", "The agreements", "Operating agreement, contracts, partners"),
    ("operations", "wrench", "Run it", "Bank, books, taxes, hiring, insurance"),
    ("funding", "dollar", "Pay for it", "Loans, grants, investors, help by group"),
    ("nonprofit", "heart", "Nonprofit path", "When it's a mission, not a company"),
]

STATES = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "business_states.json")))

S = {
    "bls": ("https://www.bls.gov/bdm/us_age_naics_00_table7.txt",
            "Bureau of Labor Statistics: survival of private sector establishments by opening year (Business Employment Dynamics, Table 7)"),
    "plan": ("https://www.sba.gov/business-guide/plan-your-business/write-your-business-plan", "SBA: write your business plan"),
    "market": ("https://www.sba.gov/business-guide/plan-your-business/market-research-competitive-analysis",
               "SBA: market research and competitive analysis"),
    "structure": ("https://www.sba.gov/business-guide/launch-your-business/choose-business-structure", "SBA: choose a business structure"),
    "llc": ("https://www.irs.gov/businesses/small-businesses-self-employed/limited-liability-company-llc", "IRS: limited liability company (LLC)"),
    "scorp": ("https://www.irs.gov/businesses/small-businesses-self-employed/s-corporations", "IRS: S corporations"),
    "scomp": ("https://www.irs.gov/businesses/small-businesses-self-employed/s-corporation-compensation-and-medical-insurance-issues",
              "IRS: S corporation compensation and medical insurance issues"),
    "ein": ("https://www.irs.gov/businesses/small-businesses-self-employed/get-an-employer-identification-number",
            "IRS: get an employer identification number (EIN)"),
    "boi": ("https://www.fincen.gov/boi", "FinCEN: beneficial ownership information reporting"),
    "tm": ("https://www.uspto.gov/trademarks/basics/why-register-your-trademark", "USPTO: why register your trademark"),
    "licenses": ("https://www.sba.gov/business-guide/launch-your-business/apply-licenses-permits", "SBA: apply for licenses and permits"),
    "taxes": ("https://www.sba.gov/business-guide/manage-your-business/pay-taxes", "SBA: pay taxes (with every state's revenue department)"),
    "lookup": ("https://www.sba.gov/counseling/launch-your-business/state-registration-lookup/", "SBA: state registration lookup"),
    "se": ("https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes",
           "IRS: self-employment tax (Social Security and Medicare taxes)"),
    "est": ("https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes", "IRS: estimated taxes"),
    "records": ("https://www.irs.gov/businesses/small-businesses-self-employed/how-long-should-i-keep-records", "IRS: how long should I keep records?"),
    "p583": ("https://www.irs.gov/publications/p583", "IRS Publication 583: starting a business and keeping records"),
    "762": ("https://www.irs.gov/taxtopics/tc762", "IRS Topic 762: independent contractor or employee"),
    "hire": ("https://www.sba.gov/business-guide/manage-your-business/hire-manage-employees", "SBA: hire and manage employees"),
    "insure": ("https://www.sba.gov/business-guide/launch-your-business/get-business-insurance", "SBA: get business insurance"),
    "loans": ("https://www.sba.gov/funding-programs/loans", "SBA: loans"),
    "grants": ("https://www.sba.gov/funding-programs/grants", "SBA: grants"),
    "cdfi": ("https://www.cdfifund.gov/faq", "U.S. Treasury CDFI Fund: frequently asked questions"),
    "regcf": ("https://www.sec.gov/resources-small-businesses/exempt-offerings/regulation-crowdfunding", "SEC: Regulation Crowdfunding"),
    "vets": ("https://www.sba.gov/business-guide/grow-your-business/veteran-owned-businesses", "SBA: veteran-owned businesses"),
    "wbc": ("https://www.sba.gov/local-assistance/resource-partners/womens-business-centers", "SBA: Women's Business Centers"),
    "local": ("https://www.sba.gov/local-assistance", "SBA: find local assistance (SBDCs, SCORE, Women's Business Centers, VBOCs)"),
    "score": ("https://www.score.org/", "SCORE: free business mentoring"),
    "ilgp": ("https://www.bia.gov/service/loans/ilgp", "Bureau of Indian Affairs: Indian Loan Guarantee and Insurance Program"),
    "pass": ("https://www.ssa.gov/redbook/eng/pass.htm", "Social Security: Plan to Achieve Self-Support (PASS)"),
    "fee1023": ("https://www.irs.gov/charities-non-profits/form-1023-and-1023-ez-amount-of-user-fee",
                "IRS: Form 1023 and 1023-EZ user fees"),
    "ez": ("https://www.irs.gov/charities-non-profits/do-you-have-the-required-financial-information",
           "IRS: Form 1023-EZ financial limits"),
    "990n": ("https://www.irs.gov/charities-non-profits/annual-electronic-filing-requirement-for-small-exempt-organizations-form-990-n-e-postcard",
             "IRS: Form 990-N (e-Postcard)"),
}

# ---------- Free help, for every page ----------
FREE_HELP = [
    ("https://www.score.org/", "peer_support", "A free mentor", "SCORE: volunteer business mentors"),
    ("https://www.sba.gov/local-assistance", "map_pin", "Free advisers near you", "SBA: SBDCs, Women's Business Centers, VBOCs"),
    ("https://www.sba.gov/business-guide", "book", "The SBA business guide", "U.S. Small Business Administration"),
]

# ---------- Part 1: value ----------
VALUE_PARTS = [
    ("peer_support", "<strong>Who it's for.</strong> One kind of person or business, specific enough to find. &ldquo;Everyone&rdquo; is nobody."),
    ("comfort", "<strong>Their problem.</strong> Something that costs them time, money or worry right now, in their words."),
    ("wrench", "<strong>What you do about it.</strong> Plain words. What they get, not how clever it is."),
    ("chart", "<strong>The result.</strong> What's different for them after: hours saved, money saved, a worry gone."),
    ("differs", "<strong>Why you instead.</strong> What they use now, including doing it themselves or doing nothing, and why yours is better."),
]
TEST_IT = [
    ("chat_q", "Talk to 10 to 20 people who have the problem. Not friends being nice. People who'd actually buy."),
    ("clock", "Ask about the last time the problem happened: what they did, what it cost, who they called. Past behavior beats &ldquo;would you buy this?&rdquo;"),
    ("no", "Don't pitch in these talks. Listen. If you're talking more than they are, you're selling, not learning."),
    ("dollar", "Then ask for money. A preorder, a deposit, a paid trial, a signed letter of intent. A compliment isn't a customer."),
    ("reuse", "Change the idea based on what you heard. Then test again. This is cheaper than finding out after you've signed a lease."),
]
RED_FLAGS = [
    ("no", "&ldquo;Everyone needs this.&rdquo; Then nobody in particular will buy it first."),
    ("no", "&ldquo;Nobody else does this.&rdquo; Usually it means nobody pays for it, or you haven't looked yet."),
    ("no", "&ldquo;My friends love it.&rdquo; Friends don't pay full price, and they won't tell you it's bad."),
    ("no", "&ldquo;We'll figure out pricing later.&rdquo; Price is part of the idea. If it can't cover its costs, it isn't a business yet."),
]

# ---------- Part 2: plan ----------
CANVAS = [
    ("Customer segments", "The specific people or businesses you serve."),
    ("Value proposition", "The unique value you bring them."),
    ("Channels", "How you reach them and how they buy."),
    ("Customer relationships", "How customers deal with you: in person, online, by subscription."),
    ("Revenue streams", "How the business makes money."),
    ("Key activities", "What you do that gives you an edge."),
    ("Key resources", "What you use to create the value: people, money, equipment, know-how."),
    ("Key partnerships", "Suppliers, subcontractors and others you depend on."),
    ("Cost structure", "Your biggest costs."),
]
PRICING = [
    ("dollar", "<strong>The floor:</strong> what one sale costs you (materials, shipping, payment fees, your time) plus a fair share of the rent and other monthly bills. Below that, every sale loses money."),
    ("search", "<strong>The market:</strong> what people pay for the closest thing now, including the do-it-yourself version. You don't have to match it, but you do have to explain the difference."),
    ("chart", "<strong>The value:</strong> what it's worth to the customer. If you save a contractor 10 hours a week, that's worth more than your cost to do it. Price toward the value, not your cost."),
    ("yes", "Count your own pay as a cost. If the plan only works because you work for free, it doesn't work."),
    ("reuse", "Start with a price you can defend and raise it as you prove yourself. It's easier to give a discount than to take one back."),
]
STRATEGY = [
    ("navigation", "<strong>Pick where you'll win.</strong> A narrow niche, speed, service, a location, or price. One of them, on purpose. Small businesses rarely win on lowest price."),
    ("calendar", "<strong>Set three 90-day goals</strong> you can count: paying customers, money in the bank, customers who came back."),
    ("chart", "<strong>Watch three numbers every week:</strong> sales, cash on hand, and what you spent. Cash running out kills businesses that were otherwise working."),
    ("map_pin", "<strong>Start where you already have trust:</strong> your town, your trade, your community, your old coworkers."),
]

# ---------- Part 3: structure ----------
STRUCT_ROWS = [
    ("Sole proprietorship", "Just you", "Yes. You're on the hook for the business's debts.", "On your personal return, plus self-employment tax",
     "Least. Often nothing to file with the state.", "Testing an idea, low-risk work"),
    ("General partnership", "Two or more people", "Yes, each partner.", "Passes through to the partners' returns",
     "Low, but get a written partnership agreement", "Rarely the best pick: an LLC protects you for little more"),
    ("Limited liability company (LLC)", "One or more members", "Protected in most cases", "One owner: like a sole owner. Two or more: like a partnership. Can elect to be taxed as a corporation or S corp.",
     "State filing, an operating agreement, and yearly reports in many states", "Most small businesses with any real risk"),
    ("S corporation (a tax choice)", "Up to 100 shareholders, one class of stock", "No, if the company is a corporation or LLC", "Passes through to owners, but owners who work in it must be paid a reasonable salary",
     "Payroll, Form 2553, a corporate return every year", "Profitable businesses where an accountant says it saves money"),
    ("C corporation", "Shareholders", "Strongest protection", "Corporate tax, then dividends are taxed again",
     "Most: board, officers, minutes, more reporting", "Raising money from investors, or planning to sell"),
    ("Benefit corporation", "Shareholders", "No", "Taxed like a C corporation", "Some states require a yearly benefit report",
     "A for-profit company that also commits to a public benefit"),
    ("Cooperative", "Its members, the people who use it", "Depends on how it's formed in your state", "Depends on how it's formed",
     "State filing and member rules", "Groups of workers, farmers, buyers or neighbors who share the profit"),
    ("Nonprofit corporation", "No owners", "No", "Can be tax-exempt after the IRS approves it", "State filing, a board, IRS application, yearly IRS return",
     "A mission that serves the public, where profit can't go to owners"),
]
QUICK_PICKS = [
    ("sliders", "<strong>Just testing an idea, alone, low risk?</strong> A sole proprietorship is fine to start. You can form an LLC later."),
    ("shield", "<strong>Customers on your property, work in people's homes, driving, food, or anything that could hurt someone?</strong> An LLC, plus insurance. The LLC protects your house and savings; insurance pays the claim."),
    ("peer_support", "<strong>Two or more owners?</strong> An LLC with a written operating agreement. Not a handshake partnership."),
    ("chart", "<strong>Raising money from investors?</strong> A corporation. Investors usually expect one."),
    ("heart", '<strong>A mission, not a profit?</strong> A <a href="nonprofit.html">nonprofit</a>, or a fiscal sponsor while you test it.'),
]
PROTECT = [
    ("dollar", "Keep business money in a business account. Don't pay your groceries from it or the rent on your home."),
    ("document", "Sign contracts in the company's name, as its owner or manager, not just your own name."),
    ("no", "Banks and landlords often ask owners to sign a <strong>personal guarantee</strong>. If you sign one, you owe that debt yourself, LLC or not."),
    ("shield", "An LLC doesn't cover your own mistakes. If you personally hurt someone, you can still be sued. That's what insurance is for."),
]

# ---------- Part 4: formation ----------
FORM_STEPS = [
    ("search", "<strong>Pick a name and check it.</strong> Search your state's business name database, the federal trademark database at USPTO.gov, and whether the web address is free. Using a name builds rights to it where you use it. A federal trademark registration gives you rights across the whole country."),
    ("idcard", "<strong>A name that isn't your legal name?</strong> Sole owners usually register it as a trade name or &ldquo;doing business as&rdquo; (DBA) name with the state or county."),
    ("document", "<strong>File with your state.</strong> An LLC files articles of organization (some states call it a certificate of formation). A corporation files articles of incorporation. Your state's filing office is in the table below. Fees differ by state; you can file yourself without paying a filing service."),
    ("map_pin", "<strong>Name a registered agent.</strong> A person or company with a street address in the state who accepts legal papers for the business. It can be you, if you have an address in the state and are there in business hours."),
    ("dollar", "<strong>Get an EIN from the IRS.</strong> Free, online, in minutes, after the state has approved your LLC or corporation. You need one for employees, a corporation, or an LLC with two or more owners. Even when you don't, it keeps your Social Security number off customer forms."),
    ("lock", "<strong>Open a business bank account.</strong> Banks usually ask for the state filing and the EIN."),
    ("store", "<strong>Register for state taxes.</strong> If you'll sell taxable goods or services, get a sales tax permit before your first sale. If you'll hire, register for withholding and unemployment insurance."),
    ("yes", "<strong>Get licenses and permits.</strong> Federal ones for regulated work, state ones for many trades, and city or county ones for most everything else, including zoning for a home business."),
    ("calendar", "<strong>Put the yearly filings on your calendar.</strong> Many states require an annual or every-other-year report and fee to keep your business in good standing."),
]
FED_LICENSE = ("Agriculture shipped across state lines, alcohol, aviation, firearms and explosives, fish and wildlife, commercial fishing, "
               "shipping by sea, drilling or mining on federal land, nuclear energy, radio and TV broadcasting, and oversize trucks")

# ---------- Part 5: documents ----------
DOCS = [
    ("document", "Operating agreement (LLC)", "Every LLC, even with one owner. Banks often ask for it.", [
        "Who owns what percent, and what each person put in: money, equipment, work",
        "Who manages it and which decisions need a vote of all owners",
        "How profits are split and when money is paid out",
        "What happens if an owner wants out, dies, divorces, or stops showing up (a buy-sell section)",
        "How a new owner comes in, and how the business closes",
    ], "Without one, your state's default rules decide these things for you, and they may not be what you'd have chosen."),
    ("document", "Bylaws (corporation or nonprofit)", "Every corporation and nonprofit.", [
        "How many directors, how they're chosen and for how long",
        "The officers and their jobs",
        "Meetings, notice, quorum and voting",
        "For a corporation, how shares are issued and transferred; for a nonprofit, a conflict of interest policy",
    ], ""),
    ("peer_support", "Founder or partner agreement", "Any business with two or more people starting it.", [
        "Each person's role, hours and money in",
        "Vesting: owners earn their share over time, so someone who leaves in month three doesn't keep half",
        "What happens in a deadlock",
        "Who owns the name, the ideas and the customer list if it falls apart",
    ], "Most partner fights are about things nobody wrote down while everyone was still friends."),
    ("lock", "Who owns the work (IP assignment)", "Anyone who builds something for the business: founders, contractors, designers.", [
        "Everything made for the business belongs to the business",
        "Covers logos, code, recipes, designs, photos, writing and customer lists",
    ], "Work an outside contractor makes can belong to the contractor unless a written contract says it's yours."),
    ("send", "Customer agreement", "Anyone selling services, custom work, or anything paid in installments.", [
        "Exactly what you'll deliver and by when",
        "Price, deposit, when payment is due and late fees",
        "How changes are handled and priced",
        "Cancellations and refunds",
        "What you're not responsible for, and any warranty",
    ], "A one-page agreement signed before work starts settles most arguments before they start."),
    ("store", "Supplier and vendor agreements", "Anyone buying materials or services the business depends on.", [
        "Price, quantity and when it's delivered",
        "Quality, and what happens if it's late or wrong",
        "How either side can end it",
    ], ""),
    ("wrench", "Contractor agreement", "Anyone you pay who isn't an employee.", [
        "The job, the price and the deadline",
        "That they control how and when they do the work",
        "That the work they make belongs to the business",
    ], ""),
    ("ramps_home", "Lease", "Any business renting space.", [
        "Length, renewal options and rent increases",
        "What you can use the space for",
        "Who pays for repairs and build-out",
        "Any personal guarantee, and for how long",
    ], ""),
    ("dollar", "Loan or investment papers", "Any money from family, friends or investors.", [
        "A loan: amount, interest, payment schedule, what happens if you can't pay",
        "An investment: what share they get and what rights come with it",
    ], "Write it down even with family. Selling a piece of your company can be a securities offering under federal law; get advice before you take investor money."),
]
CONTRACTOR_TEST = [
    ("sliders", "<strong>Behavioral control:</strong> does the business control or have the right to control what the worker does and how?"),
    ("dollar", "<strong>Financial control:</strong> does the business control the business side of the job, like how the worker is paid, who provides tools, and expenses?"),
    ("peer_support", "<strong>Relationship:</strong> are there written contracts, benefits like insurance or vacation, and will the work continue? Is it a key part of the business?"),
]
REVIEW = [
    ("peer_support", "A free SCORE mentor or Small Business Development Center adviser can walk through your drafts with you."),
    ("rights_legal", "Your state or county bar association runs a lawyer referral service, often with a low-cost first meeting."),
    ("school", "Many law schools run free clinics for small businesses and nonprofits."),
]

# ---------- Part 6: operations ----------
MONEY_HOUSE = [
    ("lock", "<strong>One business bank account from day one.</strong> Every dollar in and out goes through it."),
    ("document", "<strong>Write down every sale and every expense</strong> the week it happens, with the receipt. A spreadsheet works to start. Bookkeeping software helps once you have many sales."),
    ("calendar", "<strong>Check the books against the bank every month.</strong> It catches mistakes and theft early."),
    ("clock", "<strong>Keep records at least 3 years</strong>, the IRS's general rule. Keep them 6 years if income you left off is more than 25 percent of what you reported, 7 years for a bad debt claim, at least 4 years for payroll tax records, and forever if you never filed or the return was fraudulent."),
]
TAX_LIST = [
    ("document", "<strong>Income tax:</strong> a sole owner or one-owner LLC reports on Schedule C with their personal return. Partnerships and multi-owner LLCs file a partnership return, S corporations Form 1120-S, and C corporations their own corporate return."),
    ("dollar", "<strong>Self-employment tax:</strong> 15.3 percent (12.4 percent Social Security, 2.9 percent Medicare) on your net earnings once they reach $400 a year. In 2026 the Social Security part stops at $184,500 of earnings. You can deduct half of it, the &ldquo;employer&rdquo; part."),
    ("calendar", "<strong>Estimated taxes:</strong> nobody withholds from your business income, so you pay four times a year if you expect to owe $1,000 or more (corporations: $500). Set aside part of every payment so the bill isn't a surprise."),
    ("store", "<strong>Sales tax:</strong> set by your state, and sometimes your city or county. Register before your first taxable sale, collect it, and pay it on the state's schedule."),
    ("map_pin", "<strong>State taxes:</strong> state income tax depends on your structure, and some states charge a franchise tax on corporations or LLCs."),
]
HIRE_STEPS = [
    "Get an EIN.",
    "Have each new hire fill out Form W-4 for federal tax withholding.",
    "Check that they can work in the U.S. with Form I-9.",
    "Report new hires to your state's new-hire directory.",
    "Put up the required federal and state workplace posters.",
    "Get workers' compensation insurance.",
    "Register with your state workforce agency for unemployment insurance.",
    "Withhold and pay payroll taxes, and file the quarterly and yearly payroll reports.",
]
INSURANCE = [
    ("shield", "<strong>General liability:</strong> someone gets hurt or their property gets damaged because of your business."),
    ("store", "<strong>Product liability:</strong> you make or sell a product."),
    ("chat_q", "<strong>Professional liability:</strong> you give advice or professional services and a mistake costs a client."),
    ("ramps_home", "<strong>Commercial property:</strong> your equipment, inventory and space. Working from home? Your homeowner's policy may not cover business equipment; ask about a home-based business rider."),
    ("document", "<strong>A business owner's policy</strong> bundles several of these, often for less."),
    ("peer_support", "<strong>With employees:</strong> workers' compensation, unemployment and disability insurance, as your state requires."),
]
YEAR = [
    ("calendar", "<strong>Every month:</strong> books checked against the bank, sales tax if your state wants it monthly."),
    ("dollar", "<strong>April, June, September and January:</strong> estimated tax payments."),
    ("document", "<strong>January:</strong> W-2s to employees, 1099 forms to contractors who crossed the IRS threshold."),
    ("idcard", "<strong>Your state's date:</strong> annual or every-other-year report and fee, and license renewals. Renewing is easier than reapplying."),
    ("shield", "<strong>Every year:</strong> review your insurance, your prices and your agreements."),
]

# ---------- Part 7: funding ----------
FUND_LADDER = [
    ("store", "<strong>Customers first.</strong> Preorders, deposits, a paid pilot. Money from customers costs nothing and proves the idea."),
    ("dollar", "<strong>Your own savings</strong>, and starting small enough to afford it. Keep the day job until sales cover your costs, if you can."),
    ("peer_support", "<strong>Family and friends</strong>, in writing: a loan with a payment schedule, or a share of the company with papers that say so. Only take what they can afford to lose."),
    ("medical", "<strong>Microloans and SBA-backed loans</strong> through lenders, community lenders and nonprofits. Details below."),
    ("chart", "<strong>Investors</strong>, only if you're building something that can grow big fast. You give up part of the company and some control."),
]
SBA_LOANS = [
    ("dollar", "<strong>Microloans:</strong> $50,000 or less, through nonprofit lenders, often with training. SBA says &ldquo;even those with bad credit may qualify for startup funding.&rdquo;"),
    ("document", "<strong>7(a) loans:</strong> up to $5 million for working capital, equipment, supplies, real estate, or buying a business. You need to be a for-profit business in the U.S. that can't get credit elsewhere on reasonable terms."),
    ("ramps_home", "<strong>504 loans:</strong> long-term, fixed-rate loans through Certified Development Companies for buildings, land and big equipment. Not for working capital or inventory."),
    ("search", "<strong>Lender Match</strong> is SBA's free tool that connects you with lenders. You apply through the lender, not the SBA."),
]
GRANT_TRUTH = [
    ("no", "SBA says plainly: it &ldquo;does not provide grants for starting and expanding a business.&rdquo;"),
    ("chart", "Real federal grants for businesses are mostly for research and development (the SBIR and STTR programs) and for exporting (STEP, through states)."),
    ("map_pin", "State, city and private grants exist, are competitive, and are usually small. Pitch contests and prizes are more common."),
    ("no", "Never pay anyone a fee to get you a &ldquo;free government grant.&rdquo;"),
    ("heart", 'Grants mostly go to nonprofits. If your idea is a mission, see the <a href="nonprofit.html">nonprofit path</a> and <a href="https://travisvought.com/grants/" target="_blank" rel="noopener">Grants for Real<span class="sr"> (opens in a new tab)</span></a>.'),
]
INVESTORS = [
    ("peer_support", "<strong>Angel investors</strong> put in their own money, often early, for a share."),
    ("chart", "<strong>Venture capital</strong> funds want companies that could be worth many times more. Most small businesses aren't that, and that's fine."),
    ("megaphone", "<strong>Crowdfunding for a share:</strong> Regulation Crowdfunding lets a company raise up to $5 million in 12 months from the public, online, only through an SEC-registered broker-dealer or funding portal."),
    ("store", "<strong>Rewards crowdfunding</strong> (preorders on a crowdfunding site) sells the product, not a share, and doesn't fall under those rules."),
]

# ---------- Part 8: nonprofit ----------
NP_STEPS = [
    ("search", "<strong>Check who's already doing it.</strong> Joining or partnering with an existing nonprofit is often faster than starting one. A <strong>fiscal sponsor</strong>, an existing 501(c)(3) that takes your project under its wing, lets you take tax-deductible gifts while you test the idea."),
    ("peer_support", "<strong>Pick a board.</strong> People who aren't all related to you, who'll show up and ask hard questions. Your state sets the minimum number."),
    ("document", "<strong>File articles of incorporation</strong> as a nonprofit corporation with your state. For 501(c)(3) status, they need the purpose and dissolution language the IRS expects."),
    ("document", "<strong>Write bylaws and a conflict of interest policy.</strong> The board adopts them at its first meeting."),
    ("dollar", "<strong>Get an EIN</strong> from the IRS, free."),
    ("send", "<strong>Apply for 501(c)(3) status.</strong> Form 1023 costs $600; the shorter Form 1023-EZ costs $275. Both are filed and paid online through Pay.gov."),
    ("map_pin", "<strong>Register with your state</strong> before asking the public for money, if your state requires it, and apply for any state tax exemption."),
    ("calendar", "<strong>File every year.</strong> Most small groups file the Form 990-N e-Postcard."),
]
NP_FACTS = [
    ("document", "<strong>1023-EZ:</strong> for groups whose gross receipts haven't been and won't be over $50,000 in any of three years, with total assets of $250,000 or less."),
    ("calendar", "<strong>990-N:</strong> for groups with gross receipts normally $50,000 or less, due by the 15th day of the 5th month after the year ends: May 15 for a calendar year."),
    ("no", "<strong>Miss three years in a row</strong> of the yearly IRS return, and the group automatically loses its tax-exempt status."),
    ("dollar", "<strong>Nonprofits can pay people</strong>, including founders who work there, a reasonable wage. What they can't do is hand profits to insiders."),
]


def page_icons():
    return ({HUB: "store", f"{DIR}/builder.html": "sliders"} | {f"{DIR}/{p[0]}.html": p[1] for p in PAGES})


def front_door(ic):
    """The Start a business panel on the Earth Rules home page."""
    return (f'<section aria-labelledby="biz-h" class="panel"><h2 id="biz-h">Start a business</h2>'
            f'<p class="lead2">From idea to open, in order.</p>'
            f'<p>What you need, why you need it, and a free builder that turns your answers into a checklist, a one-page plan and starter agreements.</p>'
            f'<div class="finder"><a href="{HUB}">{ic("store")}<span>Start here</span></a>'
            f'<a href="{DIR}/builder.html">{ic("sliders")}<span>Build my plan</span></a></div></section>')


def state_table(ext):
    rows = "".join(f'<tr><th scope="row">{name}</th><td>{ext(urls[0], office)}</td></tr>' for _, (name, office, urls) in STATES.items())
    return (f'<table><caption class="sr">Business filing office for each state and DC</caption>'
            f'<thead><tr><th scope="col">State</th><th scope="col">Where to file</th></tr></thead><tbody>{rows}</tbody></table>')


def build(page, ic, ext, checklist, tiles, URLS):
    crumb0 = [("Earth Rules", "https://earthrules.org/"), ("Start a business", "https://earthrules.org/" + HUB)]

    def ext_tiles(items, cls="tile-blue"):
        return '<ul class="tiles">' + "".join(
            f'<li><a class="tile {cls}" href="{h}" target="_blank" rel="noopener"><span class="pic">{ic(i)}</span>'
            f'<span class="tl">{w}</span><span class="th">{g}</span><span class="sr"> (opens in a new tab)</span></a></li>'
            for h, i, w, g in items) + "</ul>"

    def sources(keys):
        items = "".join(f"<li>{ext(*S[k])}</li>" for k in keys)
        return (f'<section aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ul class="src">{items}</ul>'
                f'<p class="checked">Checked {CHECKED}.</p></section>')

    def nextup(n):
        if n < len(PAGES):
            nx = PAGES[n]
            return (f'<nav class="nextup rg-money" aria-label="Next up"><a class="nx" href="{nx[0]}.html">'
                    f'<small>Part {n + 1} of {len(PAGES)}</small><b>{nx[2]}</b>{ic("bigarrow")}</a>'
                    f'<a class="all" href="index.html">Start a business: all parts</a></nav>')
        return (f'<nav class="nextup rg-money" aria-label="Next up"><a class="nx" href="builder.html">'
                f'<small>That&rsquo;s all {len(PAGES)} parts</small><b>Build my plan</b>{ic("bigarrow")}</a>'
                f'<a class="all" href="index.html">Start a business: all parts</a></nav>')

    def builder_cta(text="Answer a few questions and get your own checklist, one-page plan and starter agreements."):
        return (f'<section aria-labelledby="cta-h" class="panel"><h2 id="cta-h">{ic("sliders")} Do it for your business</h2>'
                f'<p>{text} Free. Nothing you type leaves your device.</p>'
                f'<div class="finder"><a href="{{P}}{DIR}/builder.html">{ic("sliders")}<span>Build my plan</span></a></div></section>')

    def tensec(what, todo):
        return (f'<section class="tensec rg-money" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2>'
                f'<p><strong>What it is:</strong> {what}</p><p><strong>What to do:</strong> {todo}</p></section>')

    def part(n, slug, title, desc, h1, lead, body, src):
        URLS.append(page(f"{DIR}/{slug}.html", f"{title} | Start a business | Earth Rules", desc,
                         f"{KICKER} · PART {n} OF {len(PAGES)}", h1, lead, body + nextup(n) + sources(src),
                         crumbs=crumb0 + [(PAGES[n - 1][2], f"https://earthrules.org/{DIR}/{slug}.html")]))

    help_tiles = ext_tiles(FREE_HELP)
    part_tiles = '<ol class="tiles bz-path">' + "".join(
        f'<li><a class="tile" href="{{P}}{DIR}/{p[0]}.html"><span class="pic">{ic(p[1])}</span><span class="tl">{i}. {p[2]}</span>'
        f'<span class="th">{p[3]}</span></a></li>' for i, p in enumerate(PAGES, 1)) + "</ol>"
    who = ext_tiles([
        ("https://guide.vethomeguard.org/opportunities/business/", "veterans", "Veteran-owned", "Business grants and help: Veteran Resource Guide"),
        ("https://mobilitytalk.org/disability-jobs.html", "equipment", "Living with a disability", "Vocational rehab and PASS: Mobility Talk"),
        ("https://www.yogamomtalk.com/", "children", "Mom or parent", "Yoga Mom Talk"),
        ("https://ninas-map.com/", "map_pin", "Native American or Indigenous", "Nina's Map"),
        ("https://afromaps.org/", "independent_living", "Black-owned", "Funding, land and organizing: Afromaps"),
        ("https://www.yogamomtalk.com/latino/", "language", "Latino or Hispanic", "Yoga Mom Talk"),
        ("https://www.yogamomtalk.com/aapi/", "globe", "Asian American or Pacific Islander", "Yoga Mom Talk"),
        ("https://travisvought.com/grants/", "funding", "A nonprofit or a grant", "Grants for Real"),
    ])

    # ---------- hub ----------
    hub = f"""{tensec("A plain guide to starting a business the right way: know who you serve, run the numbers, pick a structure, file the papers, sign the right agreements, set up the money, and pay for it. Plus a free builder that does the first draft for you.",
                      "Go through the eight parts in order, or jump into the builder and come back to the parts it points you to.")}
{builder_cta("Answer about a dozen questions. Get a recommended structure, a checklist for your state, your value proposition, a one-page plan, your break-even, and starter drafts of the agreements you'll need.")}
<section aria-labelledby="bp-h"><h2 id="bp-h">The path, in order</h2><p class="lead2">Each part builds on the one before it.</p>{part_tiles}</section>
<section aria-labelledby="bw-h" class="panel"><h2 id="bw-h">Why do it in this order</h2>
<p>About 1 in 5 new businesses close within a year. Half are gone within five years, and about a third make it to ten, according to the Bureau of Labor Statistics, which tracked businesses that opened in March 2015.</p>
<p>The order here front-loads the cheap mistakes. Finding out nobody will pay costs a few conversations in part 1. Finding it out after a lease and a loan costs your savings. Partners who settle the hard questions in writing in part 5 don't have to settle them in court.</p></section>
<section aria-labelledby="bh-h"><h2 id="bh-h">Free help from real people</h2><p class="lead2">Free mentors and advisers in every state.</p>{help_tiles}
<p>SCORE mentors are volunteers, many of them retired business owners. Small Business Development Centers, Women's Business Centers and Veterans Business Outreach Centers give free or low-cost advising and classes. All of them can help you check what you make with the builder.</p></section>
<section aria-labelledby="bg-h"><h2 id="bg-h">Help made for you</h2><p class="lead2">Business help, funding and programs for your community.</p>{who}</section>
{sources(["bls", "local", "score", "wbc", "vets"])}
"""
    URLS.append(page(HUB, "Start a business: a step-by-step guide and free plan builder | Earth Rules",
                     "How to start a business the right way, in order: value proposition, pricing and a one-page plan, choosing an LLC or "
                     "other structure, state filing and EIN, operating and partner agreements, banking, taxes, insurance, funding and the "
                     "nonprofit path. Plus a free builder that makes your checklist and starter agreements.",
                     KICKER, "Start a business.", "What you need, why you need it, and in what order. Plus a builder that does the first draft.",
                     hub, crumbs=crumb0))

    # ---------- 1. value ----------
    body = f"""{tensec("Your value proposition: the reason a specific person would pay you instead of doing what they do now.",
                       "Write it in one sentence. Then get real people with the problem to tell you, with money, whether you're right.")}
<section aria-labelledby="v1-h"><h2 id="v1-h">{ic("chat_q")} The one sentence</h2>
<div class="worksheet"><p>For <span class="blank">(who)</span>, who <span class="blank">(have this problem)</span>, I <span class="blank">(do this)</span>, so they <span class="blank">(get this result)</span>. Unlike <span class="blank">(what they do now)</span>, mine <span class="blank">(the difference)</span>.</p></div>
<p><strong>Example:</strong> For contractors in central Ohio who lose weekends to paperwork, I do their invoices and permit filings by Monday, so they get paid faster and stop working Sundays. Unlike doing it themselves or hiring an office manager, it costs a few hours a month.</p>
<p>The five parts of that sentence:</p>{checklist(VALUE_PARTS)}</section>
<section aria-labelledby="v2-h"><h2 id="v2-h">{ic("search")} Test it before you spend</h2>{checklist(TEST_IT)}
<p>SBA's guide to market research covers the numbers side: how big the market is, who your competitors are, and what they charge. Your library and your Small Business Development Center can get you into paid market databases for free.</p></section>
<section aria-labelledby="v3-h"><h2 id="v3-h">{ic("no")} Warning signs</h2>{checklist(RED_FLAGS)}</section>
{builder_cta("The builder writes your value proposition from your answers and puts it at the top of your one-page plan.")}
"""
    part(1, "value", "Your value proposition", "How to write a value proposition in one sentence, how to test it with real customers before you spend money, and the warning signs that an idea isn't a business yet.",
         "Your value.", "Who it's for, what problem it solves, and why they'd pay you.", body, ["market", "plan"])

    # ---------- 2. plan ----------
    canvas = "".join(f'<li><strong>{t}:</strong> {d}</li>' for t, d in CANVAS)
    body = f"""{tensec("A one-page plan, a price that covers your costs and your pay, and the number of sales you need to break even.",
                       "Fill in the nine boxes. Then do the break-even math below with your real numbers.")}
<section aria-labelledby="p1-h"><h2 id="p1-h">{ic("document")} The one-page plan</h2>
<p>The SBA describes two kinds of business plan. A traditional plan is long and detailed, and lenders and investors commonly ask for it. A lean plan fits on one page and &ldquo;can take as little as one hour to make.&rdquo; Start with the lean one. Write the long one when a lender asks.</p>
<p>The nine parts of a lean plan:</p><ol class="steps">{canvas}</ol></section>
<section aria-labelledby="p2-h"><h2 id="p2-h">{ic("dollar")} Set your price</h2>{checklist(PRICING)}</section>
<section aria-labelledby="p3-h"><h2 id="p3-h">{ic("chart")} The break-even math</h2>
<div class="worksheet">
<p><strong>What you keep from each sale</strong> = price &minus; what one sale costs you</p>
<p><strong>Sales a month to break even</strong> = monthly bills (rent, phone, software, insurance, your pay) &divide; what you keep from each sale</p>
<p><strong>Months your cash lasts</strong> = cash you have &divide; how much more goes out than comes in each month</p></div>
<p><strong>Example:</strong> You sell at $40 and each one costs you $15, so you keep $25. Your monthly bills, including $1,000 for yourself, come to $1,500. You need 60 sales a month, about 3 every workday, to break even. If you can only make 30, the price, the costs or the plan has to change.</p></section>
<section aria-labelledby="p4-h"><h2 id="p4-h">{ic("navigation")} Your strategy, in four lines</h2>{checklist(STRATEGY)}</section>
{builder_cta("The builder fills in the one-page plan from your answers and does the break-even math for you.")}
"""
    part(2, "plan", "Plan and price", "A one-page business plan (the nine boxes of a lean plan), three ways to set a price, the break-even formula with a worked example, and a simple strategy.",
         "Plan and price.", "One page, a real price, and the number of sales that keeps the lights on.", body, ["plan", "market"])

    # ---------- 3. structure ----------
    rows = "".join(f"<tr><th scope=\"row\">{r[0]}</th>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in STRUCT_ROWS)
    body = f"""{tensec("The legal shape of your business. It decides who's on the hook if something goes wrong, how it's taxed, and how much paperwork it takes.",
                       "Most small businesses with any real risk pick an LLC. Read the quick picks, then check the table.")}
<section aria-labelledby="s1-h"><h2 id="s1-h">{ic("sliders")} Quick picks</h2>{checklist(QUICK_PICKS)}</section>
<section aria-labelledby="s2-h"><h2 id="s2-h">{ic("document")} Every option side by side</h2>
<div class="tablewrap" role="region" aria-label="Table: every option side by side" tabindex="0"><table><thead><tr><th scope="col">Structure</th><th scope="col">Who owns it</th><th scope="col">Are you personally liable?</th><th scope="col">How it's taxed (federal)</th><th scope="col">Paperwork</th><th scope="col">Good for</th></tr></thead><tbody>{rows}</tbody></table></div></section>
<section aria-labelledby="s3-h"><h2 id="s3-h">{ic("dollar")} How the IRS sees an LLC</h2>
<p>The IRS doesn't have its own LLC tax category. By default, a one-owner LLC is taxed as if the business were you, and an LLC with two or more owners is taxed as a partnership. An LLC can choose to be taxed as a corporation (Form 8832) or as an S corporation.</p>
<p>The S corporation choice is made on Form 2553, signed by every shareholder. It can save on self-employment tax once profits are steady, because owners take part of their income as distributions. The catch: the IRS requires a &ldquo;reasonable&rdquo; salary for the work owners do before any distributions, and it can reclassify payments that dodge it. Ask an accountant before you choose it.</p></section>
<section aria-labelledby="s4-h"><h2 id="s4-h">{ic("shield")} Keep the protection working</h2>{checklist(PROTECT)}</section>
{builder_cta("The builder recommends a structure from your answers and says why.")}
"""
    part(3, "structure", "Pick a business structure", "Sole proprietorship, partnership, LLC, S corporation, C corporation, benefit corporation, cooperative or nonprofit: who's liable, how each is taxed, the paperwork, and quick picks.",
         "Pick a structure.", "Who's on the hook, how it's taxed, and how much paperwork it takes.", body, ["structure", "llc", "scorp", "scomp"])

    # ---------- 4. formation ----------
    body = f"""{tensec("The steps that make your business legal: the name, the state filing, a federal tax number, tax accounts, and licenses.",
                       "Go down the list in order. Find your state's filing office in the table.")}
<section aria-labelledby="f1-h"><h2 id="f1-h">{ic("idcard")} The steps, in order</h2><ol class="steps">{"".join(f"<li>{t}</li>" for _, t in FORM_STEPS)}</ol></section>
<section aria-labelledby="f2-h"><h2 id="f2-h">{ic("dollar")} The EIN, without the scam</h2>
<p>The IRS gives out EINs free, online, in minutes. It warns: &ldquo;Beware of websites that charge for an EIN.&rdquo; If you're forming an LLC or corporation, the IRS says to form it with your state first, then apply.</p>
<p>The online application works Monday to Friday, 6 a.m. to 1 a.m. Eastern. Finish it in one sitting: it times out after 15 minutes of inactivity, and each responsible person can get one EIN a day.</p>
<p>{ext("https://www.irs.gov/businesses/small-businesses-self-employed/get-an-employer-identification-number", "Apply for an EIN on IRS.gov")}.</p></section>
<section aria-labelledby="f3-h"><h2 id="f3-h">{ic("lock")} Beneficial ownership reports</h2>
<p>Since FinCEN's rule took effect on August 14, 2026, U.S. companies and U.S. people are exempt from filing beneficial ownership information (BOI) reports. If a letter or email says you owe a BOI filing or fee for a U.S. business, check it against {ext("https://www.fincen.gov/boi", "FinCEN's own page")} before you pay anyone.</p></section>
<section aria-labelledby="f4-h"><h2 id="f4-h">{ic("yes")} Licenses and permits</h2>
<p>Most small businesses need some mix of federal, state and local licenses. A <strong>federal license</strong> is needed for: {FED_LICENSE}.</p>
<p>States license many trades and professions. Cities and counties license and permit most everything else, from restaurants and construction to retail and home businesses. Call your city or county clerk and your state's business office and ask, &ldquo;What do I need to do this here?&rdquo; Write down each renewal date.</p></section>
<section aria-labelledby="f5-h"><h2 id="f5-h">{ic("map_pin")} Where to file, state by state</h2>
<p>Each link goes to the state's own business filing office. Your state's revenue department, for sales tax and withholding, is listed on SBA's {ext("https://www.sba.gov/business-guide/manage-your-business/pay-taxes", "pay taxes page")}.</p>
<div class="tablewrap" role="region" aria-label="Table: where to file, state by state" tabindex="0">{state_table(ext)}</div></section>
{builder_cta("The builder puts your state's filing office and the steps that apply to you on one checklist.")}
"""
    part(4, "formation", "Make it official: name, state filing, EIN and licenses",
         "The steps to make a business legal, in order: check the name, file with your state, a registered agent, a free EIN from the IRS, BOI reports, state tax accounts, licenses and permits, and every state's filing office.",
         "Make it official.", "Name, state filing, EIN, tax accounts and licenses, in order.", body, ["licenses", "ein", "boi", "tm", "taxes", "lookup"])

    # ---------- 5. documents ----------
    def doc(icon, name, who, items, note):
        lis = "".join(f"<li>{x}</li>" for x in items)
        return (f'<div class="card"><h3>{ic(icon)} {name}</h3><p><strong>Who needs it:</strong> {who}</p>'
                f'<p><strong>What it should say:</strong></p><ul>{lis}</ul>' + (f"<p>{note}</p>" if note else "") + "</div>")
    cards = "".join(doc(*d) for d in DOCS)
    body = f"""{tensec("The written agreements that keep owners, customers, suppliers and workers on the same page, and what each one should say.",
                       "Get the ones that fit your business written and signed before money or work changes hands.")}
<section aria-labelledby="d1-h"><h2 id="d1-h">{ic("document")} The agreements, one by one</h2><div class="grid">{cards}</div></section>
<section aria-labelledby="d2-h"><h2 id="d2-h">{ic("wrench")} Contractor or employee?</h2>
<p>Calling someone a contractor doesn't make them one. The IRS looks at the whole relationship, in three groups:</p>{checklist(CONTRACTOR_TEST)}
<p>If you're unsure, you can ask the IRS to decide with Form SS-8. Getting it wrong can mean back payroll taxes.</p></section>
<section aria-labelledby="d3-h"><h2 id="d3-h">{ic("rights_legal")} Getting them checked</h2>
<p>The builder writes starter drafts. They're a starting point, not legal advice. Have someone who knows your state's law read them before anyone signs, especially an operating agreement, a partner agreement or a lease.</p>{checklist(REVIEW)}</section>
{builder_cta("The builder writes starter drafts of the agreements your answers call for: operating agreement, founder agreement, customer agreement and contractor agreement.")}
"""
    part(5, "documents", "The agreements every business needs",
         "What an operating agreement, bylaws, a founder agreement, an IP assignment, customer and supplier contracts, a contractor agreement, a lease and loan papers should say, the IRS contractor test, and where to get them checked.",
         "The agreements.", "Write down the hard questions while everyone's still friends.", body, ["structure", "762"])

    # ---------- 6. operations ----------
    body = f"""{tensec("The money side of running it: a bank account, simple books, the taxes you owe, hiring the right way, and insurance.",
                       "Open the account, start the books on day one, set aside tax money from every payment, and put the dates on your calendar.")}
<section aria-labelledby="o1-h"><h2 id="o1-h">{ic("lock")} Keep the money straight</h2>{checklist(MONEY_HOUSE)}
<p>IRS Publication 583, &ldquo;Starting a Business and Keeping Records,&rdquo; walks through it. {ext("https://www.irs.gov/publications/p583", "Read it on IRS.gov")}.</p></section>
<section aria-labelledby="o2-h"><h2 id="o2-h">{ic("dollar")} Taxes</h2>{checklist(TAX_LIST)}</section>
<section aria-labelledby="o3-h"><h2 id="o3-h">{ic("peer_support")} Hiring your first employee</h2><ol class="steps">{"".join(f"<li>{s}</li>" for s in HIRE_STEPS)}</ol>
<p>Paying contractors instead? Read the contractor test on <a href="documents.html">the agreements</a> page first.</p></section>
<section aria-labelledby="o4-h"><h2 id="o4-h">{ic("shield")} Insurance</h2>{checklist(INSURANCE)}
<p>Every business with employees needs workers' compensation, unemployment and disability insurance as its state requires, says the SBA. Get quotes from two or three agents, and tell them exactly what you do.</p></section>
<section aria-labelledby="o5-h"><h2 id="o5-h">{ic("calendar")} Your business year</h2>{checklist(YEAR)}</section>
{builder_cta("The builder adds the tax, hiring and insurance steps your answers call for to your checklist.")}
"""
    part(6, "operations", "Run it: bank, books, taxes, hiring and insurance",
         "How to run the money side of a small business: a business bank account, bookkeeping, how long to keep records, income, self-employment, estimated and sales taxes, hiring your first employee, insurance and a yearly calendar.",
         "Run it.", "A bank account, simple books, the taxes, the hiring steps and insurance.", body,
         ["p583", "records", "se", "est", "taxes", "hire", "insure", "762"])

    # ---------- 7. funding ----------
    body = f"""{tensec("Where startup money really comes from, cheapest first: customers, savings, family, loans, then investors. And what's true about grants.",
                       "Start as small as you can, get customers to pay early, and borrow only for things that make you money.")}
<section aria-labelledby="g1-h"><h2 id="g1-h">{ic("dollar")} Cheapest money first</h2><ol class="steps">{"".join(f"<li>{t}</li>" for _, t in FUND_LADDER)}</ol></section>
<section aria-labelledby="g2-h"><h2 id="g2-h">{ic("document")} SBA-backed loans</h2>{checklist(SBA_LOANS)}
<p>{ext("https://www.sba.gov/funding-programs/loans", "SBA loans and Lender Match")}.</p></section>
<section aria-labelledby="g3-h"><h2 id="g3-h">{ic("map_pin")} Community lenders (CDFIs)</h2>
<p>Community development financial institutions are banks, credit unions and loan funds certified by the U.S. Treasury to serve low-income communities. Many lend to people that regular banks turn down, and many pair the loan with coaching. The Treasury's CDFI Fund doesn't lend to people or businesses itself; it funds the CDFIs.</p>
<p>Find one near you in the CDFI Fund's {ext("https://www.cdfifund.gov/awards/state-awards", "award database")} (pick your state and the CDFI Program) or its list of certified CDFIs, linked from the {ext("https://www.cdfifund.gov/faq", "CDFI Fund FAQ")}.</p></section>
<section aria-labelledby="g4-h"><h2 id="g4-h">{ic("funding")} The truth about grants</h2>{checklist(GRANT_TRUTH)}</section>
<section aria-labelledby="g5-h"><h2 id="g5-h">{ic("chart")} Investors</h2>{checklist(INVESTORS)}</section>
<section aria-labelledby="g6-h"><h2 id="g6-h">{ic("peer_support")} Help for your community</h2>
<ul class="check">
<li>{ic("veterans")}<span><strong>Veterans and service members:</strong> Veterans Business Outreach Centers give business plan workshops, mentoring and training. Boots to Business runs on military bases worldwide, and Boots to Business Reboot serves veterans of every era. Grants and pitch prizes for veteran-owned businesses are in the {ext("https://guide.vethomeguard.org/opportunities/business/", "Veteran Resource Guide")}.</span></li>
<li>{ic("equipment")}<span><strong>People with disabilities:</strong> state vocational rehabilitation can support a self-employment goal. If you get SSI or SSDI, a PASS (Plan to Achieve Self-Support) lets you set aside income to start a business without it cutting your SSI. {ext("https://mobilitytalk.org/disability-jobs.html", "Mobility Talk explains both")}.</span></li>
<li>{ic("children")}<span><strong>Women:</strong> Women's Business Centers give free to low-cost counseling and training to women starting and growing businesses. Moms and families: {ext("https://www.yogamomtalk.com/", "Yoga Mom Talk")}.</span></li>
<li>{ic("map_pin")}<span><strong>Native American and Alaska Native:</strong> the Bureau of Indian Affairs' Indian Loan Guarantee and Insurance Program backs up to 90 percent of a loan from a regular lender, up to $500,000 for an individual, for businesses at least 51 percent owned by members of federally recognized tribes. Your lender applies. More: {ext("https://ninas-map.com/", "Nina's Map")}.</span></li>
<li>{ic("independent_living")}<span><strong>Black-owned businesses:</strong> funding, land and organizing help on {ext("https://afromaps.org/", "Afromaps")}.</span></li>
<li>{ic("language")}<span><strong>Latino, Asian American and Pacific Islander families:</strong> community groups in every state on Yoga Mom Talk's {ext("https://www.yogamomtalk.com/latino/", "Latino")} and {ext("https://www.yogamomtalk.com/aapi/", "AAPI")} pages.</span></li>
</ul></section>
{builder_cta("The builder points you to the funding that fits the amount you need and who you are.")}
"""
    part(7, "funding", "Pay for it: loans, grants and investors",
         "Where startup money really comes from: customers, savings, family in writing, SBA microloans, 7(a) and 504 loans, community lenders (CDFIs), the truth about business grants, investors and crowdfunding, and help for veterans, people with disabilities, women and Native, Black, Latino and AAPI owners.",
         "Pay for it.", "Cheapest money first. And the truth about grants.", body,
         ["loans", "grants", "cdfi", "regcf", "vets", "wbc", "ilgp", "pass"])

    # ---------- 8. nonprofit ----------
    body = f"""{tensec("The path when your idea is a mission that serves the public: a nonprofit corporation, a board, and 501(c)(3) status from the IRS.",
                       "Check whether someone already does it. If not, form the corporation, pick a board, then apply to the IRS.")}
<section aria-labelledby="n1-h"><h2 id="n1-h">{ic("heart")} Is a nonprofit right?</h2>
<p>A nonprofit has no owners. Any profit goes back into the mission, a board is in charge, and donors can deduct gifts once the IRS recognizes it as a 501(c)(3). If you want to own it, sell it someday, or keep the profits, it's a business. A business can still do a lot of good.</p></section>
<section aria-labelledby="n2-h"><h2 id="n2-h">{ic("document")} The steps</h2><ol class="steps">{"".join(f"<li>{t}</li>" for _, t in NP_STEPS)}</ol></section>
<section aria-labelledby="n3-h"><h2 id="n3-h">{ic("calendar")} The numbers that matter</h2>{checklist(NP_FACTS)}</section>
<section aria-labelledby="n4-h"><h2 id="n4-h">{ic("funding")} Paying for it</h2>
<p>Most nonprofit money comes from individual donors, events, earned income and grants. {ext("https://travisvought.com/grants/", "Grants for Real")} explains how grant funding actually works, how to get ready for it, and where the money is.</p></section>
{builder_cta("Pick &ldquo;a nonprofit&rdquo; in the builder and it makes a nonprofit checklist and a starter outline of bylaws.")}
"""
    part(8, "nonprofit", "Start a nonprofit: the 501(c)(3) path",
         "How to start a nonprofit: whether it's right, fiscal sponsors, a board, articles and bylaws, an EIN, Form 1023 or 1023-EZ and their fees, state registration, and the yearly Form 990-N.",
         "Nonprofit path.", "When it's a mission, not a company.", body, ["fee1023", "ez", "990n", "structure"])

    # ---------- builder ----------
    data = json.dumps({"states": {k: [v[0], v[1], v[2][0]] for k, v in STATES.items()},
                       "links": {k: v[0] for k, v in S.items()}}).replace("</", "<\\/")
    opts = "".join(f'<option value="{k}">{v[0]}</option>' for k, v in sorted(STATES.items(), key=lambda kv: kv[1][0]))

    def text(fid, label, hint="", ph=""):
        hid = f' aria-describedby="{fid}-hint"' if hint else ""
        return (f'<div class="bz-field"><label for="{fid}">{label}</label>'
                + (f'<p class="bz-hint" id="{fid}-hint">{hint}</p>' if hint else "")
                + f'<input type="text" id="{fid}" name="{fid}" autocomplete="off"{hid}' + (f' placeholder="{ph}"' if ph else "") + "></div>")

    def num(fid, label, hint=""):
        hid = f' aria-describedby="{fid}-hint"' if hint else ""
        return (f'<div class="bz-field"><label for="{fid}">{label}</label>'
                + (f'<p class="bz-hint" id="{fid}-hint">{hint}</p>' if hint else "")
                + f'<input type="number" id="{fid}" name="{fid}" min="0" step="any" inputmode="decimal"{hid}></div>')

    def radios(name, legend, options, icon):
        r = "".join(f'<label class="bq-opt"><input type="radio" name="{name}" value="{v}"{" checked" if i == 0 else ""}><span>{t}</span></label>'
                    for i, (v, t) in enumerate(options))
        return f'<fieldset class="bq"><legend><span class="pic">{ic(icon)}</span><span class="bq-q">{legend}</span></legend>{r}</fieldset>'

    def checks(name, legend, options, icon, hint=""):
        r = "".join(f'<label class="bq-opt"><input type="checkbox" name="{name}" value="{v}"><span>{t}</span></label>' for v, t in options)
        return (f'<fieldset class="bq"><legend><span class="pic">{ic(icon)}</span><span class="bq-q">{legend}</span></legend>'
                + (f'<p class="bz-hint">{hint}</p>' if hint else "") + r + "</fieldset>")

    form = f"""<form id="bz-form" class="bqform" novalidate>
<fieldset class="bq"><legend><span class="pic">{ic("chat_q")}</span><span class="bq-n">Step 1 of 4</span><span class="bq-q">Your idea</span></legend>
{text("bz-name", "Business name, if you have one", "Leave it blank if you don't have one yet.")}
{text("bz-what", "What will you sell?", "Plain words. A product, a service, or both.", "Example: weekly lawn care")}
{text("bz-who", "Who is it for?", "One kind of customer, specific enough to find.", "Example: older homeowners in my county")}
{text("bz-problem", "What problem does it solve for them?", "", "Example: they can't keep up with the yard")}
{text("bz-now", "What do they do about it now?", "Including doing it themselves, or doing nothing.", "Example: ask family, or let it go")}
{text("bz-edge", "Why would they pick you instead?", "", "Example: same crew every week, one call does it all")}
</fieldset>
{radios("bz-kind", "Is it a business or a mission?", [("biz", "A business: I want to own it and keep the profit"), ("np", "A nonprofit: a mission that serves the public, no owners")], "heart")}
<fieldset class="bq"><legend><span class="pic">{ic("map_pin")}</span><span class="bq-n">Step 2 of 4</span><span class="bq-q">Where and who</span></legend>
<div class="bz-field"><label for="bz-state">Which state will it be in?</label><select id="bz-state" name="bz-state"><option value="">Pick a state</option>{opts}</select></div>
</fieldset>
{radios("bz-owners", "How many people will own it?", [("1", "Just me"), ("2", "Two or more of us")], "peer_support")}
{checks("bz-risk", "Will the business do any of these?", [
        ("food", "Make, serve or sell food or drinks"), ("homes", "Work in customers' homes or on their property"),
        ("visit", "Have customers come to my place"), ("drive", "Drive for work, deliver or haul"),
        ("advice", "Give professional advice or services"), ("product", "Make or sell a physical product"),
        ("online", "Sell online to people in other states"), ("federal", "Alcohol, firearms, aviation, trucking or other federally regulated work")],
        "shield", "Tick all that fit. They change your insurance, licenses and structure.")}
{radios("bz-help", "Who will work for it in the first year?", [("none", "Just me, or just the owners"), ("contract", "Contractors or freelancers"), ("staff", "Employees")], "wrench")}
{radios("bz-money", "How will you pay to get started?", [("self", "My savings and early sales"), ("family", "Family or friends"), ("loan", "A loan"), ("invest", "Investors who'd own part of it")], "dollar")}
<fieldset class="bq"><legend><span class="pic">{ic("chart")}</span><span class="bq-n">Step 3 of 4</span><span class="bq-q">Your numbers (rough guesses are fine)</span></legend>
{num("bz-price", "Price of one sale, in dollars", "One item, one job, or one month of service.")}
{num("bz-cost", "What one sale costs you, in dollars", "Materials, shipping, payment fees, a helper's time.")}
{num("bz-fixed", "Monthly bills, in dollars", "Rent, phone, software, insurance, gas. Not counting your own pay.")}
{num("bz-pay", "What you want to pay yourself each month, in dollars")}
{num("bz-cash", "Cash you have to start, in dollars")}
{num("bz-start", "One-time startup costs, in dollars", "Equipment, filing fees, a first batch of stock.")}
</fieldset>
{checks("bz-me", "Step 4 of 4: anything here fit you? (optional)", [
        ("vet", "Veteran or service member"), ("dis", "Living with a disability"), ("woman", "Woman"), ("parent", "Mom or parent"),
        ("native", "Native American or Alaska Native"), ("black", "Black"), ("latino", "Latino or Hispanic"), ("aapi", "Asian American or Pacific Islander")],
        "comfort", "This only picks which help links to show you. It isn't saved or sent anywhere.")}
<p><button type="submit" class="bq-go">{ic("sliders")} Build my plan</button></p></form>"""

    body = f"""{tensec("A free builder. Answer a few questions and get a recommended structure, a checklist for your state, your value proposition, a one-page plan and strategy, the break-even math and starter drafts of your agreements.",
                       "Fill in what you know. Skip what you don't. Press Build my plan. Then print it or save it as a file.")}
<section aria-labelledby="bzp-h" class="panel"><h2 id="bzp-h">{ic("lock")} Private by design</h2>
<p>Everything happens in your browser. Nothing you type is saved on this site or sent anywhere. When you close the page, it's gone, so print it or save the file before you leave.</p></section>
{form}
<noscript><p>The builder needs JavaScript. Everything it does is also explained, step by step, in the <a href="index.html">eight parts of this guide</a>.</p></noscript>
<section id="bz-out" aria-labelledby="bz-out-h" hidden tabindex="-1"><h2 id="bz-out-h">{ic("document")} Your plan</h2>
<p class="bz-actions"><button type="button" class="bq-go" id="bz-print">{ic("printer")} Print</button> <button type="button" class="bq-showall" id="bz-save">{ic("document")} Save as a file</button> <span id="bz-saved" role="status"></span></p>
<div id="bz-result" class="printable"></div></section>
<section aria-labelledby="bzw-h"><h2 id="bzw-h">{ic("book")} What the builder is, and isn't</h2>
<p>It's a first draft built from your answers and the eight parts of this guide. The agreements are starting points with blanks for you to fill, not legal advice. Have a lawyer, an accountant or a free SCORE or SBDC adviser look over anything you'll sign or file.</p></section>
<script type="application/json" id="bz-data">{data}</script>
<script src="{{P}}assets/business-builder.js" defer></script>
"""
    URLS.append(page(f"{DIR}/builder.html", "Business plan builder: checklist, one-page plan and starter agreements | Earth Rules",
                     "A free builder that turns a few answers into a recommended business structure, a checklist with your state's filing "
                     "office, a value proposition, a one-page plan, break-even math, and starter operating, founder, customer and contractor "
                     "agreements. Runs in your browser; nothing is saved or sent.",
                     f"{KICKER} · BUILDER", "Build my plan.", "A few answers in. Your checklist, plan and starter agreements out.",
                     body, crumbs=crumb0 + [("Build my plan", f"https://earthrules.org/{DIR}/builder.html")]))
