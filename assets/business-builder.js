/* Earth Rules business plan builder.
   Everything runs in this browser tab. Nothing is stored (no cookies, no localStorage) and nothing is sent anywhere:
   the plan is built from the form, shown on the page, and can be printed or saved as a local text file. */
(function () {
  "use strict";
  var form = document.getElementById("bz-form");
  var dataEl = document.getElementById("bz-data");
  var out = document.getElementById("bz-out");
  var result = document.getElementById("bz-result");
  if (!form || !dataEl || !out || !result) return;
  var data = JSON.parse(dataEl.textContent);
  var L = data.links || {};
  var SITE = "https://earthrules.org/business/";
  var lastText = "";

  var DISCLAIMER = "STARTING POINT, NOT LEGAL ADVICE. Fill in the blanks, then have a lawyer, an accountant or a free SCORE or SBDC adviser review it before anyone signs.";

  // ---------- reading the form ----------
  function val(id) {
    var el = document.getElementById(id);
    return el ? el.value.replace(/\s+/g, " ").trim() : "";
  }
  function num(id) {
    var v = val(id);
    if (v === "") return null;
    var n = parseFloat(v.replace(/[$,]/g, ""));
    return isNaN(n) || n < 0 ? null : n;
  }
  function radio(name) {
    var el = form.querySelector('input[name="' + name + '"]:checked');
    return el ? el.value : "";
  }
  function ticks(name) {
    var r = {};
    var els = form.querySelectorAll('input[name="' + name + '"]:checked');
    for (var i = 0; i < els.length; i++) r[els[i].value] = true;
    return r;
  }
  function any(obj, keys) {
    for (var i = 0; i < keys.length; i++) if (obj[keys[i]]) return true;
    return false;
  }
  function money(n) {
    var whole = Math.abs(n - Math.round(n)) < 0.005;
    return "$" + n.toLocaleString("en-US", { minimumFractionDigits: whole ? 0 : 2, maximumFractionDigits: whole ? 0 : 2 });
  }
  function blank(s, what) { return s || "[" + what + "]"; }
  function cap(s) { return s ? s.charAt(0).toUpperCase() + s.slice(1) : s; }
  function lower1(s) { return s ? s.charAt(0).toLowerCase() + s.slice(1) : s; }
  function noDot(s) { return s.replace(/[.!]+$/, ""); }

  // ---------- link helpers (a segment is a string or {t, url}) ----------
  function link(t, url) { return { t: t, url: url }; }
  function src(key, t) { return L[key] ? link(t, L[key]) : t; }
  function here(page, t) { return link(t, SITE + page); }

  // ---------- the plan ----------
  function build() {
    var a = {
      name: val("bz-name"), what: noDot(val("bz-what")), who: noDot(val("bz-who")),
      problem: noDot(val("bz-problem")), now: noDot(val("bz-now")), edge: noDot(val("bz-edge")),
      kind: radio("bz-kind") || "biz", state: val("bz-state"), owners: radio("bz-owners") || "1",
      risk: ticks("bz-risk"), help: radio("bz-help") || "none", fund: radio("bz-money") || "self",
      price: num("bz-price"), cost: num("bz-cost"), fixed: num("bz-fixed"), pay: num("bz-pay"),
      cash: num("bz-cash"), start: num("bz-start"), me: ticks("bz-me")
    };
    a.np = a.kind === "np";
    a.st = a.state && data.states[a.state] ? data.states[a.state] : null; // [name, office, url]
    a.label = a.name || (a.np ? "your nonprofit" : "your business");
    a.Label = a.name || (a.np ? "Your nonprofit" : "Your business");

    var S = [];
    var rec = structure(a);
    S.push({ h: "Recommended structure", items: [{ p: [rec.title + "."] }, { p: [rec.why] }].concat(
      rec.later ? [{ p: rec.later }] : []).concat([{ p: ["More on each structure: ", here("structure.html", "Pick a structure"), "."] }]) });
    S.push(valueProp(a));
    var nums = numbers(a);
    if (nums) S.push(nums);
    S.push(strategy(a));
    S.push({ h: "Your checklist, in order", items: [{ ol: a.np ? npChecklist(a) : bizChecklist(a, rec) }] });
    S.push(canvas(a));
    S.push(funding(a));
    S.push(helpFor(a));
    S.push(docs(a, rec));
    return { title: a.Label + ": starting plan", date: new Date().toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric" }), sections: S };
  }

  function structure(a) {
    var riskBox = any(a.risk, ["food", "homes", "visit", "drive", "advice", "product"]);
    if (a.np) return {
      key: "np", title: "A nonprofit corporation, then 501(c)(3) status from the IRS",
      why: "You said it's a mission that serves the public, with no owners. A nonprofit corporation has a board instead of owners, and any profit goes back into the mission. If you want to own it or keep the profits someday, it's a business instead."
    };
    if (a.fund === "invest") return {
      key: "corp", title: "A corporation (C corporation)",
      why: "You plan to take money from investors. Investors usually expect to buy shares in a corporation, with a board and bylaws. Ask your investors what they need before you file, since changing structure later costs money.",
      later: null
    };
    if (a.owners === "2") return {
      key: "mllc", title: "An LLC with two or more members, and a signed operating agreement",
      why: "With more than one owner, a handshake partnership leaves every owner on the hook for the others' business debts and decisions. An LLC keeps business debts separate from your personal money, and the operating agreement writes down who owns what, who decides, and what happens when someone leaves.",
      later: ["Later, once profit is steady, ask an accountant whether electing S corporation taxes would cut your self-employment tax. ", src("scorp", "IRS: S corporations"), "."]
    };
    if (riskBox || a.help === "staff") return {
      key: "llc", title: "A single-member LLC, plus insurance",
      why: "Your answers show real risk: customers, property, food, driving, advice, products or employees. An LLC keeps business debts and lawsuits away from your house and savings, as long as you keep business money separate. It doesn't replace insurance: the LLC protects what you own, the insurance pays the claim.",
      later: ["Later, once profit is steady, ask an accountant whether electing S corporation taxes would cut your self-employment tax. ", src("scorp", "IRS: S corporations"), "."]
    };
    return {
      key: "sole", title: "A sole proprietorship is fine to start",
      why: "You're on your own and the risk is low. A sole proprietorship needs no state filing to form, though you may still need local licenses and a trade name if you don't use your own name. Move to an LLC when you take on risk, hire, or start making steady money.",
      later: null
    };
  }

  function valueProp(a) {
    var who = blank(a.who, "who it's for");
    var lines = [
      cap(a.label) + " offers " + blank(a.what, "what you sell") + " to " + who + ".",
      "The problem it solves: " + blank(a.problem, "the problem, in their words") + ".",
      "What they do about it now: " + blank(a.now, "what they do now, including nothing") + ".",
      "Why they'd pick " + a.label + ": " + blank(a.edge, "why they'd pick you") + "."
    ];
    var items = [{ ul: [[lines[0]], [lines[1]], [lines[2]], [lines[3]]] }];
    if (!a.who || !a.problem || !a.now || !a.edge) items.push({ p: ["The parts in brackets are still open. Your value proposition isn't done until each one is something a stranger would understand."] });
    items.push({ p: ["Before you spend money, test it: talk to 10 to 20 people who fit “" + who + ",” ask about the last time the problem happened and what they did, don't pitch, then ask for a preorder or a deposit. How: ", here("value.html", "Your value"), "."] });
    return { h: "Your value proposition", items: items };
  }

  function numbers(a) {
    var items = [];
    var has = function (n) { return n !== null; };
    if (has(a.price) && a.price > 0) {
      var unit = has(a.cost) ? a.price - a.cost : null;
      if (unit !== null && unit <= 0) {
        items.push({ warn: ["Each sale " + (unit < 0 ? "loses " + money(-unit) : "breaks even") + " at these numbers. Fix the price or the cost before anything else: more sales would only make it worse."] });
      } else if (unit !== null) {
        var pct = Math.round((unit / a.price) * 100);
        items.push({ p: ["Each sale at " + money(a.price) + " leaves " + money(unit) + " after its own cost (" + pct + " percent)."] });
        var bills = has(a.fixed) ? a.fixed : 0, pay = has(a.pay) ? a.pay : 0;
        if (bills > 0) items.push({ p: ["To cover " + money(bills) + " a month in bills, you need " + Math.ceil(bills / unit) + " sales a month."] });
        if (bills + pay > 0 && pay > 0) {
          var n = Math.ceil((bills + pay) / unit);
          items.push({ p: ["To also pay yourself " + money(pay) + " a month, you need " + n + " sales a month, about " + Math.ceil(n / 4.33) + " a week."] });
        }
      } else {
        items.push({ p: ["Add what one sale costs you to see how many sales you need each month."] });
      }
    }
    if (has(a.cash) || has(a.start)) {
      var cash = has(a.cash) ? a.cash : 0, start = has(a.start) ? a.start : 0;
      var left = cash - start;
      if (left < 0) {
        items.push({ warn: ["You're " + money(-left) + " short of your startup costs. Cut the startup list, presell, or line up the money first (see the funding part below)."] });
      } else {
        var line = "After startup costs you'd have " + money(left) + " left.";
        if (has(a.fixed) && a.fixed > 0) {
          var months = Math.floor(left / a.fixed);
          line += " That pays " + (months === 1 ? "1 month" : months + " months") + " of bills if sales start slow" + (months < 3 ? ". That's thin: plan for sales to take longer than you hope." : ".");
        }
        items.push({ p: [line] });
      }
    }
    if (!items.length) return null;
    items.push({ p: ["Rough numbers are fine. Redo this whenever a price or cost changes. Pricing help: ", here("plan.html", "Plan and price"), "."] });
    return { h: "Your numbers", items: items };
  }

  function breakEven(a) {
    if (a.price === null || a.price <= 0 || a.cost === null || a.price - a.cost <= 0) return null;
    var unit = a.price - a.cost, bills = a.fixed || 0, pay = a.pay || 0;
    return { bills: bills > 0 ? Math.ceil(bills / unit) : null, all: bills + pay > 0 ? Math.ceil((bills + pay) / unit) : null };
  }

  function strategy(a) {
    var who = blank(a.who, "one specific kind of customer");
    var items = [];
    if (a.np) {
      items.push(["Where you'll make a difference: " + blank(a.what, "what you'll do") + " for " + who + ". Do that one thing well before adding programs."]);
      items.push(["First 90 days: a board in place, the state filing and EIN done, the IRS application in, and your first donors and volunteers who aren't family."]);
      items.push(["Every month, the board looks at money in, money out, cash on hand and how many people you served."]);
    } else {
      items.push(["Where you'll win: " + (a.edge ? lower1(a.edge) : "[one edge: a niche, speed, service, a location]") + ", for " + who + ". Pick one on purpose. Small businesses rarely win on lowest price."]);
      var be = breakEven(a);
      var goal = be && be.all ? be.all + " sales a month, the number that covers your bills and your pay" : be && be.bills ? be.bills + " sales a month, the number that covers your bills" : "your first 10 paying customers";
      items.push(["First 90 days: work toward " + goal + ", keep $______ in the bank, and get ______ customers to come back."]);
      items.push(["Every week, check three numbers: sales, cash on hand, and what you spent. Cash running out kills businesses that were otherwise working."]);
    }
    items.push(["Start where you already have trust: people you know who fit \u201c" + who + ",\u201d your town, your trade, your community. Ask every happy customer for one referral."]);
    return { h: "Your strategy on one page", items: [{ ul: items }, { p: ["More: ", here("plan.html", "Plan and price"), "."] }] };
  }

  function stateFiling(a, what) {
    if (a.st) return [what + " with " + a.st[0] + "'s filing office: ", link(a.st[1], a.st[2]), "."];
    return [what + " with your state's filing office. Pick your state in the builder to get the link, or use ", src("lookup", "the SBA's state registration lookup"), "."];
  }

  function bizChecklist(a, rec) {
    var r = a.risk, c = [];
    c.push(["Test the idea with real customers and get at least one deposit or preorder. ", here("value.html", "Your value")]);
    c.push(["Write the one-page plan below and run the numbers again. ", here("plan.html", "Plan and price")]);
    c.push(["Pick a name and check it: your state's business name search, the federal trademark database, and the web address. ", src("tm", "USPTO: why register a trademark")]);
    if (rec.key === "sole") {
      c.push(["No state filing is needed to be a sole proprietor. If you'll use a name that isn't your legal name, register it as a trade name or “doing business as” (DBA) name with the state or county. ", here("formation.html", "Make it official")]);
    } else {
      c.push(stateFiling(a, rec.key === "corp" ? "File articles of incorporation" : "File articles of organization (some states say certificate of formation)").concat([" Name a registered agent with a street address in the state. Fees differ by state; you don't need a paid filing service."]));
    }
    c.push(["Get a free EIN from the IRS, online, after the state approves the filing. Never pay a website for one. ", src("ein", "IRS: get an EIN")]);
    if (rec.key === "mllc") c.push(["Sign the operating agreement with every co-owner before anyone puts in money or work. Starter outline and founder term sheet are below."]);
    else if (rec.key === "llc") c.push(["Write and sign an operating agreement, even as the only owner. Banks often ask for it, and it shows the LLC is separate from you. Starter outline below."]);
    else if (rec.key === "corp") c.push(["Adopt bylaws, issue shares on paper, and sign a shareholder agreement before taking investor money. Starter outline below."]);
    c.push(["Get your licenses and permits: federal for regulated work, state for many trades, city or county for most everything else. ", src("licenses", "SBA: licenses and permits"), " Also ", src("lookup", "the SBA's state registration lookup"), "."]);
    if (r.food) c.push(["Food or drinks: talk to your county or city health department before you make or sell anything. Many states have a cottage food law that covers some foods made at home."]);
    if (r.visit) c.push(["Customers at your place: check zoning with your city or county, especially for a home business."]);
    if (r.homes) c.push(["Work in people's homes: many states and cities license contractors and trades. Check before you take a job."]);
    if (r.advice) c.push(["Advice or professional services: many fields need a state license (health, law, accounting, real estate, insurance and more). Check your state's licensing board."]);
    if (r.federal) c.push(["Federally regulated work (alcohol, firearms, aviation, trucking and others): get the federal license or permit first. The SBA lists the agencies. ", src("licenses", "SBA: licenses and permits")]);
    c.push(["Open a business bank account and run every dollar through it. Mixing money costs you deductions and can cost an LLC its protection. ", here("operations.html", "Run it")]);
    c.push(["Register for state taxes before your first sale if you'll charge sales tax, and set aside money for federal taxes: self-employment tax is 15.3 percent once net earnings reach $400 a year, and you pay estimated tax four times a year if you'll owe $1,000 or more. ", src("taxes", "SBA: pay taxes"), " and ", src("est", "IRS: estimated taxes")]);
    if (r.online) c.push(["Selling online to other states can mean collecting sales tax there once your sales to that state pass its limit. Check each state where you sell a lot. ", src("taxes", "SBA: pay taxes")]);
    c.push(insuranceLine(a));
    if (a.help === "staff") c.push(["Before the first paycheck: W-4 and I-9 for each hire, state new-hire report, workers' compensation, unemployment insurance registration, posters, and payroll tax filings. ", src("hire", "SBA: hire and manage employees")]);
    if (a.help === "contract") c.push(["Before you pay a contractor: check the IRS test (behavioral control, financial control, relationship). Calling someone a contractor doesn't make them one. Get a Form W-9 and file 1099 forms when the IRS requires them. ", src("762", "IRS Topic 762")]);
    c.push(["Keep records at least 3 years, longer in some cases, and check the books against the bank every month. ", src("records", "IRS: how long to keep records")]);
    c.push(["Put yearly filings on the calendar: many states require an annual or every-other-year report to stay in good standing."]);
    c.push(["Go over this plan with a free adviser: SBDCs, SCORE mentors, Women's Business Centers and Veterans Business Outreach Centers. ", src("local", "SBA: find local help")]);
    return c;
  }

  function insuranceLine(a) {
    var r = a.risk, k = [];
    if (r.homes || r.visit || r.food || r.product) k.push("general liability");
    if (r.product || r.food) k.push("product liability");
    if (r.advice) k.push("professional liability");
    if (r.drive) k.push("commercial auto (a personal policy may not cover business driving)");
    if (a.help === "staff") k.push("workers' compensation, which most states require once you have employees");
    if (a.np) k.push("directors and officers (D&O) coverage for the board");
    var lead = k.length ? "Get insurance quotes for " + joinList(k) + ". " : "Ask an insurance agent about general liability and a business owner's policy. ";
    return [lead + "Working from home? Your homeowner's policy may not cover business equipment. ", src("insure", "SBA: business insurance")];
  }
  function joinList(k) {
    if (k.length < 2) return k.join("");
    return k.slice(0, -1).join(", ") + (k.length > 2 ? "," : "") + " and " + k[k.length - 1];
  }

  function npChecklist(a) {
    var c = [];
    c.push(["Check who's already doing this near you. Partnering, or starting under a fiscal sponsor (an existing 501(c)(3) that takes your project under its wing), is often faster. ", here("nonprofit.html", "Nonprofit path")]);
    c.push(["Pick a board: people who aren't all related to you and who'll ask hard questions. Your state sets the minimum number."]);
    c.push(["Pick a name and check it in your state's business name search and the federal trademark database. ", src("tm", "USPTO: trademarks")]);
    c.push(stateFiling(a, "File articles of incorporation as a nonprofit corporation").concat([" For 501(c)(3) status they need the purpose and dissolution language the IRS expects."]));
    c.push(["Adopt bylaws and a conflict of interest policy at the board's first meeting. Starter outlines are below."]);
    c.push(["Get a free EIN from the IRS. Never pay a website for one. ", src("ein", "IRS: get an EIN")]);
    c.push(["Apply for 501(c)(3) status on Pay.gov: Form 1023-EZ ($275) if gross receipts won't pass $50,000 in any of three years and assets are $250,000 or less, otherwise Form 1023 ($600). ", src("fee1023", "IRS: user fees"), " and ", src("ez", "IRS: 1023-EZ limits")]);
    c.push(["Register with your state before asking the public for money, if your state requires it, and apply for any state tax exemption."]);
    c.push(["Open a bank account in the nonprofit's name, with two people looking at every statement."]);
    c.push(insuranceLine(a));
    if (a.help === "staff") c.push(["Before the first paycheck: W-4 and I-9, state new-hire report, workers' compensation and payroll tax filings. ", src("hire", "SBA: hire and manage employees")]);
    if (a.help === "contract") c.push(["Before you pay a contractor: check the IRS test for contractor or employee. ", src("762", "IRS Topic 762")]);
    c.push(["File with the IRS every year. Most small groups file the Form 990-N e-Postcard. Miss three years in a row and the group loses its tax exemption. ", src("990n", "IRS: Form 990-N")]);
    c.push(["Go over this plan with a free adviser at an SBDC or SCORE. ", src("local", "SBA: find local help")]);
    return c;
  }

  function canvas(a) {
    var fill = function (s, hint) { return s || "Fill in: " + hint; };
    var rev = a.price !== null && a.price > 0 ? money(a.price) + " per sale" + (a.np ? " or gift" : "") : "Fill in: how money comes in and how much";
    var costs = [];
    if (a.cost !== null) costs.push(money(a.cost) + " per sale");
    if (a.fixed !== null) costs.push(money(a.fixed) + " a month in bills");
    if (a.pay !== null && a.pay > 0) costs.push(money(a.pay) + " a month for your pay");
    if (a.start !== null) costs.push(money(a.start) + " to start");
    var rows = [
      ["Customer segments", fill(a.who, "the specific people or businesses you serve")],
      ["Value proposition", a.what ? cap(a.what) + (a.problem ? ". Solves: " + lower1(a.problem) : "") + (a.edge ? ". Edge: " + lower1(a.edge) : "") : "Fill in: the value you bring them"],
      ["Channels", "Fill in: how they find you and how they buy"],
      ["Customer relationships", "Fill in: in person, online, by subscription, repeat visits"],
      ["Revenue streams", rev],
      ["Key activities", "Fill in: what you do that gives you an edge"],
      ["Key resources", "Fill in: people, money, equipment and know-how you need"],
      ["Key partnerships", "Fill in: suppliers, subcontractors and others you depend on"],
      ["Cost structure", costs.length ? costs.join("; ") : "Fill in: your biggest costs"]
    ];
    return { h: "Your one-page plan", items: [
      { p: ["The SBA's nine-box lean plan. Fill in the rest in a sentence each. If a box is hard to fill, that's where the risk is. ", src("plan", "SBA: write your business plan")] },
      { table: rows }] };
  }

  function funding(a) {
    var items = [{ p: ["Start with customers' money (preorders, deposits, a paid pilot), then your own, then borrowed or invested money. ", here("funding.html", "Pay for it")] }];
    var f = a.fund;
    if (a.np) {
      items.push({ p: ["Most nonprofit money comes from individual donors, events, earned income and grants. How grants actually work and where the money is: ", link("Grants for Real", "https://travisvought.com/grants/"), "."] });
    } else if (f === "self") {
      items.push({ p: ["Savings and early sales: start as small as you can afford, keep costs that only come with a sale, and keep the day job until sales cover your costs, if you can."] });
    } else if (f === "family") {
      items.push({ p: ["Family or friends: put it in writing. A loan needs an amount, interest rate and payment dates. A share of the company needs papers that say what they own. Only take what they can afford to lose."] });
    } else if (f === "loan") {
      items.push({ p: ["Loans: SBA microloans go up to $50,000 through nonprofit lenders, and SBA 7(a) loans go up to $5 million. Community development lenders (CDFIs) often lend where banks won't. ", src("loans", "SBA: loans"), " and ", src("cdfi", "CDFI Fund")] });
    } else if (f === "invest") {
      items.push({ p: ["Investors: you give up part of the company and some control. Get every deal in writing, with a lawyer. Raising small amounts from the public online is legal through a registered platform under the SEC's Regulation Crowdfunding, up to $5 million in 12 months. ", src("regcf", "SEC: Regulation Crowdfunding")] });
    }
    if (!a.np) items.push({ p: ["The SBA doesn't give grants to start or grow a business. A few federal programs fund research and exporting. ", src("grants", "SBA: grants")] });
    if (a.me.native) items.push({ p: ["Native-owned businesses: the Bureau of Indian Affairs guarantees loans through its Indian Loan Guarantee and Insurance Program. ", src("ilgp", "BIA: ILGP")] });
    if (a.me.dis) items.push({ p: ["On SSI or SSDI: a Social Security PASS plan can set money aside to start a business without cutting your benefits. ", src("pass", "Social Security: PASS")] });
    return { h: "Paying for it", items: items };
  }

  function helpFor(a) {
    var m = a.me, items = [];
    if (m.vet) { items.push([link("Veteran Resource Guide: business help for veterans", "https://guide.vethomeguard.org/opportunities/business/")]); items.push([src("vets", "SBA: veteran-owned businesses and Veterans Business Outreach Centers")]); }
    if (m.dis) items.push([link("Mobility Talk: work and business with a disability", "https://mobilitytalk.org/disability-jobs.html")]);
    if (m.woman) items.push([src("wbc", "SBA: Women's Business Centers, free to low-cost help")]);
    if (m.parent) items.push([link("Yoga Mom Talk: help for moms and parents", "https://www.yogamomtalk.com/")]);
    if (m.native) items.push([link("Nina's Map: Native resources by state", "https://ninas-map.com/")]);
    if (m.black) items.push([link("Afromaps: Black-owned businesses and resources by state", "https://afromaps.org/")]);
    if (m.latino) items.push([link("Yoga Mom Talk: Latino groups and colleges by state", "https://www.yogamomtalk.com/latino/")]);
    if (m.aapi) items.push([link("Yoga Mom Talk: Asian American and Pacific Islander groups by state", "https://www.yogamomtalk.com/aapi/")]);
    items.push([src("local", "SBA: free local help near you (SBDCs, SCORE, Women's Business Centers, VBOCs)")]);
    items.push([src("score", "SCORE: free business mentoring")]);
    return { h: "Free help", items: [{ ul: items }] };
  }

  // ---------- document starters (plain text with blanks) ----------
  function docs(a, rec) {
    var B = "____________";
    var st = a.st ? a.st[0] : B;
    var nm = a.name || B;
    var what = a.what || B;
    var d = [];
    if (rec.key === "llc" || rec.key === "sole") {
      d.push({ title: "Operating agreement outline (one owner)" + (rec.key === "sole" ? ", for when you form an LLC" : ""), text: [
        "OPERATING AGREEMENT OF " + nm + ", LLC",
        "1. Formation. The company was formed as a limited liability company in the State of " + st + " on " + B + " by filing articles of organization.",
        "2. Office. Principal address: " + B + ". Registered agent: " + B + ".",
        "3. Purpose. Any lawful business, starting with " + what + ".",
        "4. Member. " + B + " is the only member and owns 100 percent of the company.",
        "5. Management. The member manages the company and may sign for it.",
        "6. Money put in. The member has contributed " + B + " (cash, equipment or other property). No more is required.",
        "7. Separate money. The company keeps its own bank account and books. Company money and the member's personal money are never mixed.",
        "8. Taxes. The company is taxed as " + B + " (a disregarded entity by default, or an S corporation if elected).",
        "9. Taking money out. The member may take profits out only when the company can still pay its debts.",
        "10. If the member dies or can't act. " + B + " may run the company until the member's interest passes to " + B + ".",
        "11. Closing. If the company ends, it pays its debts first; anything left goes to the member.",
        "12. Changes. This agreement changes only in writing, signed by the member.",
        "Signed: " + B + "   Date: " + B
      ] });
    }
    if (rec.key === "mllc") {
      d.push({ title: "Operating agreement outline (two or more owners)", text: [
        "OPERATING AGREEMENT OF " + nm + ", LLC",
        "1. Formation. Formed as a limited liability company in the State of " + st + " on " + B + ".",
        "2. Purpose. Any lawful business, starting with " + what + ".",
        "3. Members, money put in, and ownership:",
        "   Name: " + B + "  Puts in: " + B + "  Owns: ____ percent",
        "   Name: " + B + "  Puts in: " + B + "  Owns: ____ percent",
        "4. Management. Member-managed / manager-managed (pick one). Day-to-day decisions: " + B + ".",
        "5. Decisions that need every member's yes: borrowing over $______, selling the business or its main assets, adding a member, changing this agreement, " + B + ".",
        "6. Duties and time. Each member's role and hours: " + B + ".",
        "7. Profits and losses. Split by ownership percentage unless written otherwise. Distributions only when the company can pay its debts.",
        "8. More money later. If the company needs more money: " + B + " (optional or required, and what happens to ownership).",
        "9. Leaving (buy-sell). If a member quits, dies, becomes disabled, divorces or goes bankrupt, the other members may buy their share at " + B + " (price formula), paid over " + B + ".",
        "10. Deadlock. If members can't agree: talk, then mediation, then " + B + ".",
        "11. Outside work and competition. " + B + ".",
        "12. Books. Every member can see the books. A separate company bank account; company and personal money are never mixed.",
        "13. Taxes. Taxed as a partnership by default, or " + B + " if elected.",
        "14. Closing. Pay debts first, then return members' money put in, then split the rest by ownership.",
        "15. Changes. Only in writing, signed by every member.",
        "Signed: " + B + "   " + B + "   Date: " + B
      ] });
    }
    if (a.owners === "2" && !a.np) {
      d.push({ title: "Founder agreement term sheet", text: [
        "FOUNDER TERMS FOR " + nm,
        "Founders and ownership: " + B + " (____ percent), " + B + " (____ percent).",
        "Earning it (vesting): each founder's share is earned over ____ years; nothing earned until ____ months in.",
        "Roles and time: who does what, full time or part time: " + B + ".",
        "Money in: what each founder puts in, and whether it's a loan or a share: " + B + ".",
        "Pay: when founders start getting paid, and how much: " + B + ".",
        "Who decides: day-to-day, and what needs everyone's yes: " + B + ".",
        "Work belongs to the business: anything a founder makes for the business (code, designs, names, customer lists) belongs to the business.",
        "If a founder leaves: unearned shares go back; earned shares bought back at " + B + ".",
        "If it doesn't work: how you close down and who keeps what: " + B + ".",
        "Signed: " + B + "   " + B + "   Date: " + B
      ] });
    }
    if (rec.key === "corp") {
      d.push({ title: "Corporate bylaws and shareholder agreement outline", text: [
        "BYLAWS OF " + nm + ", INC.",
        "1. Offices and registered agent: " + B + ".",
        "2. Shareholders: annual meeting, special meetings, notice, quorum, voting by share.",
        "3. Board of directors: number (" + B + "), terms, election, removal, vacancies, meetings, quorum.",
        "4. Officers: president, secretary, treasurer; their duties; who signs contracts and checks.",
        "5. Shares: classes authorized, how shares are issued and recorded, limits on transfer.",
        "6. Books and records: what is kept and who may see it.",
        "7. Fiscal year: " + B + ".",
        "8. Changes to the bylaws: by " + B + ".",
        "SHAREHOLDER AGREEMENT (separate): who owns what; vesting for founders; right of first refusal on sales; what happens when a shareholder leaves or dies; board seats; investor rights you agree to.",
        "Before signing anything an investor sends, have your own lawyer read it."
      ] });
    }
    if (!a.np) {
      d.push({ title: "Customer agreement outline", text: [
        "AGREEMENT BETWEEN " + nm + " AND " + B + " (CUSTOMER)",
        "1. The work. " + nm + " will provide: " + what + ". Specifically: " + B + ".",
        "2. Not included: " + B + ".",
        "3. Price. " + (a.price !== null && a.price > 0 ? money(a.price) : "$______") + " " + B + " (per job, per hour, per month).",
        "4. Payment. Deposit of ____ percent before work starts. The rest due within ____ days of " + B + ". Late payments: " + B + ".",
        "5. Schedule. Start: " + B + ". Done by: " + B + ".",
        "6. Changes. Changes to the work or price are agreed in writing first.",
        "7. Customer's part: " + B + " (access, materials, approvals).",
        "8. Guarantee. " + B + " (what you promise, for how long, and how you'll fix a problem).",
        "9. Limit of liability. " + B + ".",
        "10. Canceling. Either side may cancel with ____ days' written notice; work done so far is paid for.",
        "11. Disputes. Talk first, then mediation, then " + B + ", under the laws of " + st + ".",
        "Signed: " + B + " for " + nm + "   " + B + " (customer)   Date: " + B
      ] });
    }
    if (a.help === "contract") {
      d.push({ title: "Independent contractor agreement outline", text: [
        "INDEPENDENT CONTRACTOR AGREEMENT BETWEEN " + nm + " AND " + B + " (CONTRACTOR)",
        "1. The work: " + B + ". What's delivered and by when: " + B + ".",
        "2. Pay: $______ per " + B + ", paid within ____ days of an invoice.",
        "3. Independence. The contractor decides how, when and where to do the work, uses their own tools, may work for others, and gets no employee benefits.",
        "4. Taxes and insurance. The contractor pays their own taxes, gives a Form W-9, and carries " + B + " insurance.",
        "5. Who owns the work. Work made for " + nm + " under this agreement belongs to " + nm + " once paid for.",
        "6. Confidential information: " + B + ".",
        "7. Ending it. Either side may end this agreement with ____ days' written notice.",
        "Note: the IRS looks at how the work is actually done, not at this paper. If you control how and when they work, they may be an employee.",
        "Signed: " + B + " for " + nm + "   " + B + " (contractor)   Date: " + B
      ] });
    }
    if (a.np) {
      d.push({ title: "Nonprofit bylaws outline", text: [
        "BYLAWS OF " + nm,
        "1. Name and office: " + nm + ", " + B + ".",
        "2. Purpose. Organized and operated only for charitable and educational purposes under section 501(c)(3), specifically: " + (a.what || B) + ".",
        "3. Members. The corporation has no members; the board governs. (Or describe members: " + B + ".)",
        "4. Board of directors: number (" + B + "), terms (____ years, staggered), how directors are elected, removed and replaced.",
        "5. Meetings: at least ____ a year; notice; quorum (a majority); voting; meetings by phone or video allowed.",
        "6. Officers: chair, secretary, treasurer; duties; terms.",
        "7. Committees: " + B + ".",
        "8. Money: fiscal year " + B + "; yearly budget approved by the board; two signatures for payments over $______; the board sees financial statements at every regular meeting.",
        "9. Conflicts of interest: governed by the conflict of interest policy.",
        "10. Pay: no part of the net earnings goes to any private person, except reasonable pay for services actually given.",
        "11. Records: minutes, financial records and filings kept at " + B + ".",
        "12. Changes: by a ____ vote of the board.",
        "13. Dissolution. If the corporation ends, its remaining assets go to one or more 501(c)(3) organizations, as the board decides."
      ] });
      d.push({ title: "Conflict of interest policy outline", text: [
        "CONFLICT OF INTEREST POLICY OF " + nm,
        "1. Purpose. To protect the organization when it considers a deal that might benefit a director, officer or their family.",
        "2. Who it covers: directors, officers and committee members with board-given powers.",
        "3. Financial interest: owning, working for or getting paid by someone the organization is dealing with, directly or through family.",
        "4. Duty to tell. A covered person tells the board about any possible conflict before the board acts.",
        "5. Deciding. The person with the conflict leaves the discussion and the vote. The other directors decide whether a conflict exists and whether the deal is fair and in the organization's best interest.",
        "6. Records. The minutes show who disclosed what and how the board decided.",
        "7. Yearly statement. Each covered person signs a statement every year that they've read and follow this policy.",
        "8. Breaking it. If someone breaks this policy, the board may " + B + "."
      ] });
    }
    var items = [{ p: ["Every draft below is a starting point with blanks to fill. None of it is legal advice. Have a lawyer, an accountant or a free SCORE or SBDC adviser review it before anyone signs. What each agreement covers: ", here("documents.html", "The agreements"), "."] }];
    for (var i = 0; i < d.length; i++) items.push({ doc: d[i] });
    return { h: "Starter drafts of your agreements", items: items };
  }

  // ---------- rendering ----------
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined) e.textContent = text;
    return e;
  }
  function segs(parent, list) {
    for (var i = 0; i < list.length; i++) {
      var s = list[i];
      if (typeof s === "string") { parent.appendChild(document.createTextNode(s)); continue; }
      var a = el("a", null, s.t);
      a.href = s.url;
      if (s.url.indexOf(SITE) !== 0) {
        a.target = "_blank"; a.rel = "noopener";
        a.appendChild(el("span", "sr", " (opens in a new tab)"));
      }
      parent.appendChild(a);
    }
    return parent;
  }
  function segsText(list) {
    var t = "";
    for (var i = 0; i < list.length; i++) {
      var s = list[i];
      t += typeof s === "string" ? s : s.t + " (" + s.url + ")";
    }
    return t;
  }
  function renderDOM(plan) {
    while (result.firstChild) result.removeChild(result.firstChild);
    result.appendChild(el("p", "bz-meta", plan.title + ". Made " + plan.date + " at earthrules.org/business."));
    var docN = 0;
    for (var i = 0; i < plan.sections.length; i++) {
      var sec = plan.sections[i];
      var wrap = el("div", "bz-sec");
      var hid = "bz-s" + i;
      var h = el("h3", null, sec.h); h.id = hid;
      wrap.appendChild(h);
      for (var j = 0; j < sec.items.length; j++) {
        var it = sec.items[j];
        if (it.p) wrap.appendChild(segs(el("p"), it.p));
        else if (it.warn) wrap.appendChild(segs(el("p", "bz-warn"), it.warn));
        else if (it.ol || it.ul) {
          var list = el(it.ol ? "ol" : "ul", it.ol ? "bz-todo" : null);
          var rows = it.ol || it.ul;
          for (var k = 0; k < rows.length; k++) list.appendChild(segs(el("li"), rows[k]));
          wrap.appendChild(list);
        } else if (it.table) {
          var tw = el("div", "tablewrap"), tb = el("table", "bz-canvas");
          var cap = el("caption", null, "Nine-box one-page plan"); tb.appendChild(cap);
          var body = el("tbody");
          for (var r = 0; r < it.table.length; r++) {
            var tr = el("tr"), th = el("th", null, it.table[r][0]); th.scope = "row";
            var td = el("td", /^Fill in:/.test(it.table[r][1]) ? "bz-open" : null, it.table[r][1]);
            tr.appendChild(th); tr.appendChild(td); body.appendChild(tr);
          }
          tb.appendChild(body); tw.appendChild(tb); wrap.appendChild(tw);
        } else if (it.doc) {
          docN++;
          var dh = el("h4", null, it.doc.title); dh.id = "bz-d" + docN;
          wrap.appendChild(dh);
          wrap.appendChild(el("p", "bz-warn", DISCLAIMER));
          var pre = el("pre", "bz-doc", it.doc.text.join("\n"));
          pre.setAttribute("aria-labelledby", dh.id);
          pre.tabIndex = 0;
          wrap.appendChild(pre);
        }
      }
      result.appendChild(wrap);
    }
  }
  function renderText(plan) {
    var lines = [plan.title.toUpperCase(), "Made " + plan.date + " with the Earth Rules business plan builder: " + SITE + "builder.html", ""];
    for (var i = 0; i < plan.sections.length; i++) {
      var sec = plan.sections[i];
      lines.push("", sec.h.toUpperCase(), "");
      for (var j = 0; j < sec.items.length; j++) {
        var it = sec.items[j];
        if (it.p) lines.push(segsText(it.p), "");
        else if (it.warn) lines.push("WARNING: " + segsText(it.warn), "");
        else if (it.ol) { for (var k = 0; k < it.ol.length; k++) lines.push("[ ] " + (k + 1) + ". " + segsText(it.ol[k])); lines.push(""); }
        else if (it.ul) { for (var u = 0; u < it.ul.length; u++) lines.push("- " + segsText(it.ul[u])); lines.push(""); }
        else if (it.table) { for (var r = 0; r < it.table.length; r++) lines.push(it.table[r][0] + ": " + it.table[r][1]); lines.push(""); }
        else if (it.doc) lines.push("--- " + it.doc.title + " ---", DISCLAIMER, "", it.doc.text.join("\n"), "");
      }
    }
    return lines.join("\r\n");
  }

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    out.hidden = false;
    document.getElementById("bz-saved").textContent = "";
    if (!val("bz-what") && !val("bz-who")) {
      while (result.firstChild) result.removeChild(result.firstChild);
      result.appendChild(el("p", "bz-warn", "Fill in at least what you'll sell and who it's for (step 1), then press Build my plan again."));
      lastText = "";
      out.focus();
      return;
    }
    var plan = build();
    renderDOM(plan);
    lastText = renderText(plan);
    out.focus();
  });

  document.getElementById("bz-print").addEventListener("click", function () { window.print(); });
  document.getElementById("bz-save").addEventListener("click", function () {
    var msg = document.getElementById("bz-saved");
    if (!lastText) { msg.textContent = "Build your plan first."; return; }
    var slug = (val("bz-name") || "business").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 40) || "business";
    var blob = new Blob([lastText], { type: "text/plain;charset=utf-8" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url; a.download = slug + "-plan.txt";
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
    msg.textContent = "Saved to your device as " + a.download + ".";
  });
})();
