"""AI for real work: what AI chat tools can actually do for regular people, beyond making pictures and poems.
Asked for by the owner (Travis Vought, December 7, 2026): people stop at generative AI and don't realize they can use it
for real work, so put out the things AI can actually help with and how to go about each one, the uses that cover most
people (his 80% rule). Then: third-party pros and cons of the major assistants and which is better at what, with charts,
and worked "what if" examples, because people can't figure it out until they've seen somebody else do it.
Third-party sources only on the comparison page, dated, at the product level (ChatGPT, Gemini, Claude, Copilot ...), not
model versions, because versions change every few months. Not paid by any AI company; no partners listed.
A hub and nine parts. Every claim rests on a source below, read on CHECKED. Imported by build.py; the hub sits in the
Brain region, right before AI fakes."""

DIR = "ai"
HUB = f"{DIR}/index.html"
CHECKED = "December 7, 2026"
KICKER = "EARTH RULES · AI FOR REAL WORK"

PAGES = [
    ("ask", "chat_q", "Ask, check, keep it private", "The four rules that make it work"),
    ("paperwork", "document", "Paperwork", "Letters, bills, leases, forms, appeals"),
    ("money", "dollar", "Money", "Budgets, prices, loans, scams"),
    ("work", "work_school", "Work and business", "Jobs, meetings, spreadsheets"),
    ("learn", "school", "Learn and look things up", "A tutor, research, translation"),
    ("life", "calendar", "Everyday life", "Meals, trips, health visits, hard talks"),
    ("access", "sensory", "Access", "Read aloud, describe, make it simple"),
    ("examples", "peer_support", "Watch it done", "12 real-life what-ifs, step by step"),
    ("compare", "chart", "Which AI for what", "Outside tests, charts, pros and cons"),
]

S = {
    "nber": ("https://www.nber.org/papers/w34255", "National Bureau of Economic Research, Working Paper 34255: How People Use ChatGPT (September 2025)"),
    "pew": ("https://www.pewresearch.org/chart/about-half-of-u-s-adults-now-use-ai-chatbots-up-from-a-third-in-2024/",
            "Pew Research Center: about half of U.S. adults now use AI chatbots, up from a third in 2024 (survey February 17 to 23, 2026)"),
    "pew2": ("https://www.pewresearch.org/chart/chatgpt-tops-the-list-of-chatbots-americans-use-across-age-groups/",
             "Pew Research Center: ChatGPT tops the list of chatbots Americans use, across age groups (survey February 17 to 23, 2026)"),
    "yougov": ("https://yougov.com/en-us/articles/55292-us-ai-brand-rankings-report-2026",
               "YouGov: U.S. AI brand rankings 2026 (August 6, 2026; data February 1 to July 31, 2026)"),
    "sat": ("https://www.techradar.com/pro/claude-wins-out-in-major-user-satisfaction-survey-beating-gemini-and-chatgpt-but-its-bad-news-for-grok-and-siri",
            "TechRadar: YouGov satisfaction scores for AI assistants (August 22, 2026; data March 1 to July 31, 2026)"),
    "arena": ("https://arena.ai/leaderboard/text", "LMArena: Text Arena leaderboard (updated November 22, 2026, 9.2 million votes)"),
    "zapier": ("https://zapier.com/blog/best-ai-chatbot/", "Zapier: The best AI chatbots (updated December 2026)"),
    "techtarget": ("https://www.techtarget.com/ai/tip/The-best-AI-chatbots-for-2026-Compare-features-and-costs",
                   "TechTarget: The best AI chatbots for 2026, compare features and costs (June 18, 2026)"),
    "eweek": ("https://www.eweek.com/news/top-10-ai-chatbots-ranked/", "eWeek: The top 10 AI chatbots, ranked (May 19, 2026)"),
    "ebu": ("https://www.ebu.ch/news/2025/10/ai-s-systemic-distortion-of-news-is-consistent-across-languages-and-territories-international-study-by-public-service-broadcaste",
            "European Broadcasting Union and BBC: News Integrity in AI Assistants, 22 broadcasters in 18 countries (October 22, 2025)"),
    "which": ("https://www.which.co.uk/news/article/can-you-trust-ai-chatgpt-and-other-ai-chatbots-put-to-the-test-aetjt5e0RnPB",
              "Which?: Can you trust AI? ChatGPT and other AI chatbots put to the test (November 18, 2025)"),
    "stanford": ("https://hai.stanford.edu/news/be-careful-what-you-tell-your-ai-chatbot",
                 "Stanford HAI: Be careful what you tell your AI chatbot (October 15, 2025)"),
    "prompts": ("https://blog.google/products/workspace/google-gemini-workspace-ai-prompt-tips/",
                "Google: 5 tips for writing great prompts (persona, task, context, format)"),
    "tutor": ("https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/",
              "Kestin and others: AI tutoring outperforms in-class active learning, Scientific Reports (June 2025)"),
    "bemyai": ("https://www.bemyeyes.com/bme-ai/", "Be My Eyes: Be My AI, free picture descriptions for blind and low-vision people"),
    "varep": ("https://www.va.gov/get-help-from-accredited-representative/", "VA: get help from a VA accredited representative or VSO"),
}

# ---------- the uses: anchor, icon, title, what it does, steps, what to type, how to check ----------
USES = {
    "paperwork": [
        ("letter", "document", "Read a letter or notice",
         "Government letters, court papers, insurance notices and HR letters are written to be correct, not clear. AI can turn one into plain words in seconds.",
         ["Cover your Social Security number, account numbers and case numbers with a sticky note or tape.",
          "Take a clear photo of each page, or copy and paste the text.",
          "Ask what it says, what you have to do, and by when.",
          "Ask what happens if you do nothing. That tells you how urgent it is."],
         "Explain this letter in plain words. What is it asking me to do, by what date, and what happens if I don't? [paste the letter or add the photo]",
         "Read the date and the dollar amount on the letter itself. Call the phone number printed on the letter, never one the AI gives you."),
        ("bill", "medical", "Check a bill or an insurance statement",
         "Medical bills, utility bills and insurance statements are full of codes. AI can say what each line is and point out what looks off.",
         ["Ask the billing office for an itemized bill. It lists every charge.",
          "Paste or photograph it, with your name and account number covered.",
          "Ask what each charge is and which ones look repeated or unusual.",
          "Ask it to write a short, polite note asking about those lines."],
         "Go through this bill line by line. Tell me what each charge is in plain words, and flag anything that looks charged twice or unusual. [paste the bill]",
         "Hold the bill next to your insurer's statement of what it paid. Ask the billing office before you pay a line you think is wrong. More on <a href=\"{P}reading-a-bill.html\">reading a bill</a>."),
        ("lease", "housing", "Understand a lease or contract",
         "Before you sign a lease, a phone contract, a gym membership or a car deal, AI can pull out the parts that cost you money.",
         ["Get the whole contract, not a summary from the seller.",
          "Paste it in and ask for the fees, the penalties and how to get out of it.",
          "Ask what is unusual compared with a normal contract of that kind.",
          "Make a list of questions to ask before you sign."],
         "I'm about to sign this lease. List every fee and penalty, how I can end it early, and anything unusual or one-sided. Then give me questions to ask the landlord. [paste the lease]",
         "AI is not your lawyer. For something big, call legal aid. See <a href=\"{P}fine-print.html\">fine print</a> and <a href=\"{P}rights/tenants.html\">renter rights</a>."),
        ("forms", "idcard", "Fill out a form or application",
         "Benefit applications and long forms stall people. AI can turn a form into a checklist of what to gather and help you write the long answers.",
         ["Paste the questions from the form, or a photo of the blank form.",
          "Ask it to list the papers and facts you need before you start.",
          "Ask it to interview you one question at a time for the long answers.",
          "Fill in the real form yourself, with your own facts."],
         "Here are the questions on this application. First list every paper and fact I need to gather. Then ask me one question at a time so we can write the long answers together. [paste the questions]",
         "Every answer has to be true, and your name goes on it. Never let AI guess a date, a dollar amount or a medical fact for you."),
        ("appeal", "rights_legal", "Write an appeal or a complaint",
         "Denied benefits, a wrong charge, a bad repair: a clear, calm letter that states the facts and asks for one thing works better than an angry one.",
         ["Write down what happened, with dates, in your own words. Bullet points are fine.",
          "Paste the denial letter, with numbers covered.",
          "Ask for a short, polite letter that states the facts, what you want, and by when.",
          "Ask it to point to the rule or policy, then look that rule up yourself."],
         "Write a short, polite appeal letter from me. Here's what happened: [your notes]. Here's the denial: [paste]. I'm asking them to [what you want]. Keep it to one page.",
         "Check the deadline to appeal on the letter. For VA claims, accredited Veterans Service Organization reps help for free; see the <a href=\"https://guide.vethomeguard.org/\">Veteran Resource Guide</a>."),
    ],
    "money": [
        ("budget", "dollar", "Build a budget from your real spending",
         "Most people guess where their money goes. AI can sort a month of spending into groups and total them, so you can see it.",
         ["Download last month's spending from your bank's website or app, as a spreadsheet file if it offers one.",
          "Delete the account numbers. Keep the dates, the names and the amounts.",
          "Paste it in and ask for totals by group: rent, food, gas, subscriptions and so on.",
          "Ask what you could cut first, and what a realistic monthly plan looks like."],
         "Sort these purchases into groups like rent, groceries, eating out, gas and subscriptions. Total each group. List every repeating charge. [paste your spending]",
         "Add up one group yourself to make sure the math is right. More on <a href=\"{P}money.html\">money</a>."),
        ("prices", "store", "Compare plans and prices",
         "Phone plans, car insurance quotes, internet deals: AI can line them up by what you'll really pay over a year, fees included.",
         ["Get each offer in writing, with the fine print.",
          "Paste them in together.",
          "Ask for a table of the total yearly cost, the fees and the catches.",
          "Ask which one fits how you actually use it."],
         "Compare these two phone plans. Make a table of what each costs over 12 months with every fee, what I give up with each, and which is cheaper for someone who uses about 10 GB a month. [paste both offers]",
         "Prices change. Confirm the final price on the company's own page or in writing before you switch."),
        ("loan", "funding", "Understand a loan, card or payment plan",
         "A low monthly payment can hide a high total. AI can work out what a loan really costs you from start to finish.",
         ["Copy the amount, the interest rate (APR), the length and any fees from the offer.",
          "Ask what you'd pay in total and how much of that is interest.",
          "Ask how much you'd save by paying a little extra each month.",
          "Ask it to show its math."],
         "I'm offered a $12,000 car loan at 14% APR for 72 months. What's the monthly payment, the total I'll pay, and the total interest? Show the math. What if I took 48 months instead?",
         "Check the answer with a free loan calculator or with the lender's own numbers. See <a href=\"{P}credit.html\">credit</a>."),
        ("scam", "siren", "Ask whether something is a scam",
         "A text says your package is stuck. An email says your account is locked. AI is good at spotting the usual scam signs.",
         ["Don't click the link or call the number in the message.",
          "Copy the words of the message, or screenshot it.",
          "Ask what the warning signs are and how the real company would contact you.",
          "Go to the company yourself, by typing its address or using its app."],
         "Is this text likely a scam? What are the warning signs, and how would the real company contact me? [paste the message]",
         "AI can miss a new trick. When in doubt, don't pay, and report it. See <a href=\"{P}scams.html\">scams</a> and <a href=\"{P}ai-fakes.html\">AI fakes</a>."),
        ("tax", "document", "Understand a tax form or letter",
         "AI can explain what a W-2, a 1099 or an IRS notice is and what the boxes mean, before you sit down to file.",
         ["Never paste your Social Security number. Cover it.",
          "Ask what the form is, who sends it and what you do with it.",
          "Ask what questions to bring to a tax preparer or a free tax site."],
         "What is a 1099-NEC, why did I get one, and what do I have to do with it when I file? I drove for a delivery app part time last year.",
         "Tax rules change every year. Check IRS.gov, and use the free filing options on the <a href=\"{P}taxes.html\">taxes page</a>."),
    ],
    "work": [
        ("resume", "work_school", "Write a resume for a real job posting",
         "One resume sent everywhere gets ignored. AI can rewrite yours for each job in minutes, using the words the posting uses.",
         ["Paste the job posting.",
          "Paste your old resume, or just list your jobs, dates and what you did.",
          "Ask for a one-page resume aimed at that posting, and a short cover note.",
          "Read every line and fix anything that isn't exactly true."],
         "Here's a job posting and my work history. Write a one-page resume aimed at this job, using the posting's key words where they're true for me. Then write a 5-sentence cover note. [paste both]",
         "Every line has to be true. Employers check. More on <a href=\"{P}work.html\">work and job programs</a>."),
        ("interview", "chat_q", "Practice a job interview",
         "Practicing out loud beats reading tips. AI can play the hiring manager and tell you what landed.",
         ["Paste the job posting.",
          "Ask it to interview you one question at a time.",
          "Answer the way you would in the room, typed or spoken.",
          "Ask for honest feedback after each answer."],
         "Act as the hiring manager for this job. Ask me one interview question at a time. After each answer, tell me what was strong and what to fix. [paste the posting]",
         "Look up the real company yourself: what it does, its size, recent news."),
        ("summarize", "book", "Sum up a meeting or a long document",
         "A two-hour meeting or a 40-page report can come down to a few decisions and a to-do list.",
         ["Paste the notes, the transcript or the document.",
          "Ask for the main points, the decisions and every to-do with who owns it and by when.",
          "Ask what's still unanswered."],
         "Summarize this meeting in 5 bullet points. Then list every decision, and every to-do with who's doing it and the due date. [paste the transcript]",
         "Skim the original for anything about money, dates or promises. Summaries can drop the one line that mattered."),
        ("sheets", "chart", "Fix a spreadsheet or messy list",
         "Formulas, cleanup, sorting names and addresses: AI can write the formula and explain it, so you don't have to search for an hour.",
         ["Say what program you use, like Excel or Google Sheets.",
          "Describe your columns and what you want, or paste a few sample rows with private details removed.",
          "Ask for the exact formula and where to put it.",
          "Ask it to explain the formula in plain words."],
         "In Google Sheets, column A has full names like 'Smith, Jane'. Give me a formula for column B that turns it into 'Jane Smith', and explain how it works.",
         "Test it on a few rows you can check by hand before you trust it on the whole sheet."),
        ("email", "send", "Write a work email or a hard message to a boss",
         "Asking for a raise, saying no to a project, writing a customer back: AI can help you sound clear and calm.",
         ["Say who it's to and what you need from them.",
          "Give the facts in a few bullet points.",
          "Ask for a short version in a tone you choose: friendly, firm, formal.",
          "Change the words until it sounds like you."],
         "Help me write a short, polite email to my manager asking for a raise. Facts: [your points]. Firm but friendly, under 150 words.",
         "Read it out loud before you send it. Your name is on it."),
        ("business", "store", "Start or grow a small business",
         "AI can test your idea, help set a price, draft a one-page plan and write the first version of your website or flyer.",
         ["Say what you sell, to whom, and why they'd pick you.",
          "Ask it to poke holes in the idea and list who else sells it.",
          "Ask for a price that covers your costs and a simple one-page plan.",
          "Then go talk to five real customers."],
         "I want to start a mobile dog-grooming business in a small town. Who are my likely customers, what would they pay, what will it cost me to start, and what could sink it?",
         "Real customers beat AI's guesses. Use the free <a href=\"{P}business/builder.html\">business plan builder</a> and the <a href=\"{P}business/index.html\">start a business</a> guide."),
    ],
    "learn": [
        ("tutor", "school", "Get a patient tutor for anything",
         "Fractions, the GED, a new language, a driver's test: AI never gets tired of the same question. In a 2025 Harvard study, students who used a carefully built AI tutor learned about twice as much as in a well-run class, in less time.",
         ["Say what you want to learn and where you're starting from.",
          "Ask it to teach one small step at a time.",
          "Ask it to quiz you and not give the answer until you try.",
          "Come back every day for 15 minutes."],
         "Teach me fractions like I'm starting from zero. One small step at a time. After each step, give me a practice question and wait for my answer before you explain.",
         "If a fact seems off, check it in your textbook or on Khan Academy. See <a href=\"{P}learn.html\">how to learn</a>."),
        ("fixit", "wrench", "Figure out how to fix something",
         "A leaky faucet, a check-engine light, a strange noise: a photo and a question can tell you what the part is called and what to buy.",
         ["Take a clear photo of the thing, and of any label or model number.",
          "Describe what it's doing and when.",
          "Ask what's most likely wrong, the cheapest fix, and when to call a pro."],
         "Here's a photo of the pipe under my sink. It drips when the water is running. What is this part called, what's most likely wrong, and can I fix it myself? [add photo]",
         "Turn off the water or the power first. Gas, electrical panels and brakes are for pros. See <a href=\"{P}home-repairs.html\">home repairs</a> and <a href=\"{P}car.html\">car</a>."),
        ("research", "search", "Research something, with sources",
         "Use an AI that searches the web and shows its links. Then you can check where every fact came from.",
         ["Turn on web search, or use a tool built for research.",
          "Ask your question clearly, with your state or country.",
          "Ask for the sources, and prefer official ones.",
          "Open the links and read them."],
         "What are the income limits for SNAP in Ohio for a family of three this year? Use official sources only and link each one.",
         "Big independent tests found AI answers often have wrong or missing sources. Open the links. Trust the official page over the AI."),
        ("translate", "language", "Translate a letter or a conversation",
         "A school letter in English for a grandparent who reads Spanish, a menu, a sign, a text from a neighbor: AI translates in seconds, and many apps can do it out loud.",
         ["Paste the text or take a photo.",
          "Name the language and ask for simple words.",
          "Ask it to point out anything that didn't translate well."],
         "Translate this school letter into Spanish, in simple words for my grandmother. Tell me if any part didn't translate well. [paste the letter]",
         "For a doctor, a court or anything legal, ask the office for a professional interpreter."),
        ("sides", "differs", "Understand both sides of an issue",
         "News and politics are built to make you angry. AI can lay out the strongest case on each side so you can decide for yourself.",
         ["Name the issue.",
          "Ask for the best argument on each side, from people who believe it.",
          "Ask what facts both sides agree on, and where the real disagreement is."],
         "Give me the strongest case for and against a 4-day school week, the way each side would say it. Then list the facts both sides agree on.",
         "AI can lean one way without saying so. Read sources from more than one side. See <a href=\"{P}critical-thinking.html\">critical thinking</a> and <a href=\"{P}manipulation.html\">spot the trick</a>."),
    ],
    "life": [
        ("meals", "food", "Plan a week of meals on a budget",
         "Tell it what you have, what you can spend and who you're feeding. It plans the meals and the shopping list.",
         ["List what's in your fridge and cupboard.",
          "Give your budget, how many people, and any foods you avoid.",
          "Ask for a week of dinners and one shopping list.",
          "Ask for the cheapest swaps."],
         "Plan 7 dinners for a family of 4 for under $60 total. We already have rice, eggs, frozen peas and canned beans. No pork. Give me one shopping list.",
         "Store prices differ. See <a href=\"{P}cheap-cooking.html\">cheap cooking</a> and, for food help, <a href=\"{P}basics.html\">basics</a>."),
        ("trip", "plane", "Plan a trip or a move",
         "Drive times, packing lists, a moving checklist, what to do in a new town: AI can make the plan in one go.",
         ["Say where, when, how many people and your budget.",
          "Say what matters: cheap, easy on the knees, kid-friendly, pet-friendly.",
          "Ask for a day-by-day plan and a packing list."],
         "Plan a 3-day road trip from Columbus to the Great Smoky Mountains for 2 adults on a $600 budget. Easy hikes only. Day by day, with a packing list.",
         "Check opening hours, prices and road closures on official sites before you go. See <a href=\"{P}moving.html\">moving</a>."),
        ("doctor", "medical", "Get ready for a doctor visit",
         "Doctor visits are short. AI can help you list your questions before you go and understand the words afterward.",
         ["Before: list your symptoms, when they started and what helps.",
          "Ask AI to turn them into a short list of questions for the doctor.",
          "After: paste the visit summary and ask what the words mean.",
          "Leave your name, birth date and record number out."],
         "I've had headaches most mornings for 3 weeks. Help me write a short list of what to tell my doctor and 5 questions to ask.",
         "AI is not your doctor. Ask your doctor or pharmacist before you change any medicine. In an emergency, call 911. See <a href=\"{P}checkups.html\">checkups</a>."),
        ("hard", "heart", "Say something hard, kindly",
         "An apology, saying no to family, ending something, asking for help: AI can help you find words that are honest and kind.",
         ["Say who it's to and what you need to say.",
          "Say what you're afraid will happen.",
          "Ask for two or three short versions in different tones.",
          "Make it sound like you before you send it."],
         "Help me tell my sister I can't host Christmas this year without starting a fight. I want to be kind but clear. Give me 3 short versions.",
         "Hard talks go better in person or on the phone. See <a href=\"{P}apologize.html\">how to apologize</a> and <a href=\"{P}disagree.html\">disagree well</a>."),
        ("tasks", "clock", "Break a big job into small steps",
         "Cleaning out a garage, a move, a pile of paperwork: when a job feels too big to start, AI can break it into 15-minute steps.",
         ["Describe the job and how much time you have each day.",
          "Ask for steps small enough to do in 15 minutes.",
          "Ask it to put them in order, easiest first."],
         "I need to clean out my garage but I freeze up. Break it into 15-minute steps I can do after work, easiest first.",
         "Change the plan to fit your life. Done beats perfect. See <a href=\"{P}tardy-school/index.html\">Tardy School</a>."),
        ("tech", "device", "Fix a phone or computer problem",
         "Error messages, a printer that won't print, a phone that's full: AI can walk you through the fix one step at a time.",
         ["Type the exact error message, or take a screenshot.",
          "Say what device and system you have.",
          "Ask for one step at a time, and say what happened after each one."],
         "My HP printer says 'offline' on my Windows 11 laptop. Walk me through fixing it one step at a time and wait for me after each step.",
         "Never give anyone remote access to your computer because a pop-up said to. That's a common scam."),
    ],
    "access": [
        ("describe", "camera", "Describe pictures, signs and labels",
         "For blind and low-vision people, AI can say what's in a photo: a sign, a menu, a piece of mail, a room. Be My AI, in the Be My Eyes app, does this free.",
         ["Open an app with picture description, like Be My Eyes, or the camera in your AI app.",
          "Point your phone at the thing and take the photo.",
          "Ask what it shows, or ask it to read the text out loud.",
          "Ask follow-up questions about anything in the picture."],
         "What does this piece of mail say, and who is it from? Read me the important parts. [add photo]",
         "For medicine labels and doses, also ask the pharmacist. Be My Eyes can connect you to a human volunteer too."),
        ("aloud", "speaker", "Talk instead of type, and listen instead of read",
         "Most AI phone apps let you talk out loud and hear the answer. That helps people who struggle to read or type, people with dyslexia, and anyone whose hands are full.",
         ["Open the AI app on your phone.",
          "Tap the microphone or voice button.",
          "Talk the way you'd talk to a person.",
          "Ask it to repeat or slow down when you need it."],
         "(Say out loud) Read me this letter slowly, and stop after each part so I can ask questions.",
         "Voice answers can be wrong too. For anything important, get it in writing and check it."),
        ("simple", "book", "Turn hard writing into simple writing",
         "Any page, letter or article can be rewritten in short sentences and everyday words, or turned into a checklist.",
         ["Paste the text.",
          "Ask for simple words and short sentences.",
          "Ask it to keep every date, amount and name exactly the same.",
          "Ask for a checklist if it tells you to do things."],
         "Rewrite this in very simple words and short sentences. Keep every date, dollar amount and name exactly the same. Then make a checklist of what I have to do. [paste]",
         "Hold the dates and amounts up against the original. Simplifying can drop a detail."),
        ("organize", "sliders", "Get organized when your brain works differently",
         "ADHD, autism, brain injury, memory loss or just a full life: AI can turn a mess into a list, make reminders and explain unwritten social rules.",
         ["Dump everything on your mind into one long message.",
          "Ask it to sort it into today, this week and later.",
          "Ask it to explain a confusing social situation in plain words."],
         "Here's everything I'm worried about, in no order. Sort it into today, this week and later, and pick the one thing to do first. [your list]",
         "You know your life best. Keep what helps. See <a href=\"{P}tardy-school/index.html\">Tardy School</a> and, for disability help, <a href=\"https://mobilitytalk.org/\">Mobility Talk</a>."),
    ],
}

# ---------- worked examples: anchor, icon, what-if, who, steps [(label, text)], where to learn more ----------
EXAMPLES = [
    ("owe", "document", "What if a letter says you owe money?",
     "Ray, 61, gets a letter from a state agency saying he was paid $1,240 too much in benefits.",
     [("Covered", "Ray puts tape over his case number and Social Security number, then takes a photo of both pages."),
      ("Typed", "Explain this letter in plain words. What do they say I did, what do I owe, by when, and what are my choices? [photo]"),
      ("Got back", "A plain summary: they think he earned more than he reported in March. He has 30 days to respond. The letter lists his choices: pay, set up a payment plan, ask them to waive it, or appeal."),
      ("Checked", "Ray reads the deadline and the phone number on the letter itself, not from the AI."),
      ("Then", "He calls the number on the letter, asks for the waiver form, and has AI help him write a short, true explanation of what happened in March.")],
     "paperwork.html#letter"),
    ("hospital", "medical", "What if a hospital bill looks too high?",
     "Tasha's ER bill is $3,800 after insurance. It shows only one total.",
     [("Asked", "Tasha calls the billing office and asks for an itemized bill."),
      ("Typed", "Go through this itemized bill line by line. What is each charge, and does anything look charged twice? [pasted, name and account covered]"),
      ("Got back", "The same lab test shows up twice on the same day, and one line is for a medicine she says she never got."),
      ("Checked", "She holds the bill next to her insurance company's statement of what it paid."),
      ("Then", "She has AI draft a short, polite note to billing about those two lines, sends it, and asks them to hold the bill while they look.")],
     "paperwork.html#bill"),
    ("vaclaim", "veterans", "What if you're writing a statement for a VA claim?",
     "Marcus, 47, an Army veteran, needs a personal statement for a disability claim and doesn't know where to start.",
     [("Typed", "I'm writing a personal statement for a VA disability claim. Interview me one question at a time about when the problem started in service, what happened, and how it affects me today. Don't add anything I don't say."),
      ("Got back", "Questions, one at a time: when, where, who saw it, what treatment, what's hard now at work and at home."),
      ("Then", "It turns his answers into a clear timeline in his own words. Marcus fixes every line that isn't exactly how it happened."),
      ("Checked", "He takes it to an accredited Veterans Service Organization rep, whose help is free, before filing."),
      ("Remember", "Every word has to be true. AI organizes your story. It never adds to it.")],
     "paperwork.html#appeal"),
    ("phoneplan", "store", "What if you're choosing between two phone plans?",
     "Luis is paying $95 a month and found two cheaper offers.",
     [("Typed", "Compare my current plan and these two offers. Make a table of the 12-month total with every fee, what I'd lose, and which is cheapest for someone who uses about 8 GB. [pasted all three]"),
      ("Got back", "A table: one offer is $35 cheaper a month but has a $35 activation fee and slows down after 5 GB."),
      ("Checked", "Luis confirms the prices on each company's own website."),
      ("Then", "He picks the other offer and saves about $360 a year.")],
     "money.html#prices"),
    ("budgetex", "dollar", "What if you're out of money before payday?",
     "Keisha runs out of money every month and can't see why.",
     [("Did", "She downloads last month's spending from her bank app and deletes the account numbers."),
      ("Typed", "Sort these into groups and total each one. List every repeating charge. [pasted]"),
      ("Got back", "$212 on food delivery, and 6 subscriptions she forgot, worth $71 a month."),
      ("Checked", "She adds up the subscriptions herself. They match."),
      ("Then", "She cancels four subscriptions and asks AI for a week of $50 grocery meals.")],
     "money.html#budget"),
    ("laidoff", "work_school", "What if you got laid off and need a job fast?",
     "Dale, 52, drove a forklift for 19 years and hasn't made a resume since 2006.",
     [("Typed", "Here's a warehouse supervisor job posting and my work history. Write a one-page resume aimed at this job. Use the posting's key words where they're true for me. [pasted both]"),
      ("Got back", "A clean resume that turns 'trained new guys' into 'trained 30+ new hires on safety and equipment.'"),
      ("Checked", "Dale fixes the number. It was about 20, so the resume says 20."),
      ("Then", "He asks AI to play the hiring manager, practices answers out loud for 20 minutes, and applies that night.")],
     "work.html#resume"),
    ("meeting", "book", "What if you have to run a meeting and keep the notes?",
     "Ana volunteers as secretary for her neighborhood group and hates writing the minutes.",
     [("Did", "With everyone's OK, she records the meeting on her phone and uses its transcript feature."),
      ("Typed", "Turn this transcript into meeting minutes: main points, decisions, and every to-do with who and when. [pasted]"),
      ("Got back", "One page of minutes in ten seconds."),
      ("Checked", "Ana fixes one name it got wrong and a date it missed."),
      ("Then", "She emails the minutes to the group the same night.")],
     "work.html#summarize"),
    ("ged", "school", "What if you're studying for the GED?",
     "Brandon, 34, left school in 10th grade. Math scares him.",
     [("Typed", "I'm studying for the GED math test. Start from the very basics. Teach me one small step at a time, give me a practice question after each one, and don't show the answer until I try."),
      ("Got back", "One idea at a time, a question, then a hint when he's stuck instead of the answer."),
      ("Did", "15 minutes every night on his phone for two months."),
      ("Then", "He takes the official practice test, sees what he missed, and asks AI to drill him on those parts.")],
     "learn.html#tutor"),
    ("faucet", "wrench", "What if something breaks and you can't afford a repairman?",
     "Rosa's bathroom faucet won't stop dripping.",
     [("Typed", "Here are photos of my faucet and the pipes under the sink. It drips even when it's off. What's most likely wrong, what part do I buy, and how do I fix it? [two photos]"),
      ("Got back", "Probably a worn cartridge. It names the part, says to bring the old one to the store, and lists the steps."),
      ("Checked", "Rosa watches a video from the faucet maker for her model."),
      ("Then", "She turns off the water, swaps the $18 cartridge and saves a $150 service call.")],
     "learn.html#fixit"),
    ("grandma", "language", "What if a family member doesn't read English?",
     "Mai's grandfather reads Vietnamese. The clinic sent him a letter in English.",
     [("Typed", "Translate this letter into simple Vietnamese for my grandfather. Tell me if any part didn't translate well. [pasted]"),
      ("Got back", "The letter in Vietnamese, plus a note that one medical word has no simple match."),
      ("Checked", "For his visit, Mai calls the clinic and asks for a Vietnamese interpreter."),
      ("Then", "Her grandfather knows what the letter says, and he has an interpreter at the appointment.")],
     "learn.html#translate"),
    ("sayno", "heart", "What if you have to say something hard to family?",
     "Jordan needs to tell their parents they won't be home for Thanksgiving.",
     [("Typed", "Help me tell my parents I won't be home for Thanksgiving this year. I love them, I'm tired, and I don't want a fight. Give me 3 short versions."),
      ("Got back", "Three versions: warm, short, and one that offers another weekend to visit."),
      ("Then", "Jordan mixes two of them, changes the words to sound like themself, and calls instead of texting."),
      ("Why it worked", "AI didn't make the call. It helped Jordan find the words to start.")],
     "life.html#hard"),
    ("lowvision", "camera", "What if you can't read your own mail?",
     "Earl, 78, has macular degeneration. Mail piles up because he can't read it.",
     [("Did", "His granddaughter sets up the free Be My Eyes app on his phone and shows him the Be My AI button."),
      ("Said", "He takes a photo of each envelope and asks what it is and who it's from."),
      ("Got back", "Bills, a church newsletter, a credit card offer, and a letter from Medicare."),
      ("Checked", "For the Medicare letter, he asks it to read the whole thing, then calls his daughter to go over it."),
      ("Then", "He sorts his mail himself every morning.")],
     "access.html#describe"),
]

# ---------- comparison data, third-party only ----------
PEW_USE = [("ChatGPT", 44), ("Gemini", 24), ("Copilot", 17), ("Meta AI", 14), ("Grok", 8), ("Claude", 6), ("Character.ai", 3)]
YG_PREF = [("ChatGPT", 33.7), ("Gemini", 18.2), ("Copilot", 8.2), ("Siri", 7.7), ("Claude", 6.1)]
YG_ACC = [("ChatGPT", 30.3), ("Gemini", 25.3), ("Claude", 14.4), ("Siri", 14.2), ("Copilot", 13.9)]
YG_SAT = [("Claude", 56.2), ("Gemini", 46.5), ("ChatGPT", 46.0), ("Alexa", 42.6), ("Copilot", 37.2)]
ARENA_TOP10 = [("Claude (Anthropic)", 6), ("Gemini (Google)", 3), ("Meta", 1)]

PICKS = [
    ("A bit of everything, plus talking and pictures", "ChatGPT", "Zapier (&ldquo;feature variety&rdquo;), eWeek (&ldquo;overall versatility&rdquo;)"),
    ("Research with links you can check", "Perplexity", "Zapier (&ldquo;internet deep dives&rdquo;), TechTarget, eWeek; top score in the Which? test"),
    ("Long, careful writing and editing", "Claude", "Zapier (&ldquo;writing and coding&rdquo;), eWeek (&ldquo;writing, reasoning&rdquo;), TechTarget (long documents)"),
    ("Working inside Gmail, Docs and other Google apps", "Gemini", "Zapier, TechTarget, eWeek"),
    ("Working inside Word, Excel and Outlook", "Copilot", "Zapier, TechTarget, eWeek"),
    ("Writing code or building a website", "Claude or Gemini", "Zapier (Claude), TechTarget (Gemini, &ldquo;an excellent choice for developers&rdquo;)"),
    ("Math and logic for free", "DeepSeek", "TechTarget, Zapier; Zapier flags privacy concerns with its app"),
    ("Quick help inside Facebook, Instagram or WhatsApp", "Meta AI", "Zapier (&ldquo;social media&rdquo;), eWeek"),
    ("Keeping your chats as private as possible", "Duck.ai", "Zapier (&ldquo;data privacy&rdquo;)"),
    ("Making pictures", "ChatGPT, Gemini or Meta AI", "Zapier (Claude can read pictures but can't make them)"),
]

TOOLS = [
    ("ChatGPT", "OpenAI", "The most used, with the most features.",
     ["Most features in one place: voice, pictures, files (Zapier).", "Gave the broadest answer in TechTarget's test."],
     ["Doesn't show its sources unless you ask (TechTarget).", "Second-lowest score in the Which? test; missed a planted mistake."],
     "Yes, with ads", "$8 a month (Go), $20 (Plus)"),
    ("Gemini", "Google", "Best if you live in Google's apps.",
     ["Works inside Gmail, Docs and Drive (Zapier, eWeek).", "Strong Deep Research for long reports (Zapier)."],
     ["Worst in the European broadcasters' news test: big problems in 76% of answers, mostly sources.", "Gave some risky advice in the Which? test."],
     "Yes", "$4.99 a month (AI Plus)"),
    ("Claude", "Anthropic", "Reviewers' pick for writing.",
     ["Writing and coding (Zapier); long documents (TechTarget).", "Highest satisfaction score in YouGov's survey; first in eWeek's ranking."],
     ["Can't make pictures (Zapier).", "Least used of the big ones: 6% of U.S. adults (Pew)."],
     "Yes, limited", "$17 a month, billed yearly (Pro)"),
    ("Copilot", "Microsoft", "Best if you live in Microsoft's apps.",
     ["Built into Windows, Word, Excel and Outlook (Zapier, TechTarget).", "Good phone app (Zapier)."],
     ["Features change and get retired often (Zapier).", "Missed a planted mistake in the Which? test."],
     "Yes", "Included with Microsoft 365, from $99.99 a year"),
    ("Perplexity", "Perplexity", "Built for looking things up.",
     ["Live web search with a link for every answer (Zapier, TechTarget).", "Highest score in the Which? test; most complete answer in TechTarget's."],
     ["Stronger at facts than at creative work (Zapier)."],
     "Yes, generous", "$17 a month, billed yearly (Pro)"),
    ("Meta AI", "Meta", "Already inside Facebook, Instagram and WhatsApp.",
     ["Free, and you don't need a new app (Zapier, eWeek)."],
     ["Lowest score in the Which? test.", "No easy way to keep your chats out of its training (Zapier)."],
     "Yes", "Free"),
    ("Grok", "xAI", "Tied to X (Twitter).",
     ["Strong reasoning modes; reads what's happening on X now (Zapier, eWeek)."],
     ["Accuracy problems on several topics (Zapier)."],
     "Yes, daily limits", "$7 a month, billed yearly (Plus)"),
    ("DeepSeek", "DeepSeek", "Free and strong at math and logic.",
     ["Free, good at math, logic and code (TechTarget, Zapier)."],
     ["Privacy concerns with its app (Zapier).", "TechTarget's reviewer couldn't sign up at first."],
     "Yes", "No paid chat plan"),
]


def _cap(s):
    return s[:1].upper() + s[1:]


def page_icons():
    d = {HUB: "device"}
    d.update({f"{DIR}/{p[0]}.html": p[1] for p in PAGES})
    return d


def front_door(ic):
    """The AI for real work panel on the Earth Rules home page."""
    return (f'<section aria-labelledby="ai-h" class="panel"><h2 id="ai-h">AI for real work</h2>'
            f'<p class="lead2">More than pictures and poems.</p>'
            f'<p>AI chat tools can read your mail, check a bill, build a budget, fix a resume and teach you almost anything. '
            f'Here is how, with real examples and an honest look at which one is good at what.</p>'
            f'<div class="finder"><a href="{HUB}">{ic("device")}<span>Start here</span></a>'
            f'<a href="{DIR}/examples.html">{ic("peer_support")}<span>Watch it done</span></a>'
            f'<a href="{DIR}/compare.html">{ic("chart")}<span>Which AI for what</span></a></div></section>')


def bars(caption, rows, unit, max_v, note, col1="Assistant", col2="Score"):
    """An accessible bar chart: a real table (read in order by screen readers) with a drawn bar beside each number.
    The bar is hidden from screen readers; the number is printed, so nothing depends on color or length alone."""
    body = "".join(
        f'<tr><th scope="row">{n}</th><td><div class="barrow"><span class="bar" style="width:{max(v / max_v * 100, 1):.1f}%" aria-hidden="true"></span>'
        f'<span class="val">{v:g}{unit}</span></div></td></tr>' for n, v in rows)
    return (f'<figure class="ai-chart"><div class="tablewrap"><table class="ai-bars"><caption>{caption}</caption>'
            f'<thead><tr><th scope="col">{col1}</th><th scope="col">{col2}</th></tr></thead><tbody>{body}</tbody></table></div>'
            f'<figcaption>{note}</figcaption></figure>')


def build(page, ic, ext, checklist, tiles, URLS):
    crumb0 = [("Earth Rules", "https://earthrules.org/"), ("AI for real work", "https://earthrules.org/" + HUB)]

    def ext_tiles(items):
        return '<ul class="tiles">' + "".join(
            f'<li><a class="tile tile-blue" href="{h}" target="_blank" rel="noopener"><span class="pic">{ic(i)}</span>'
            f'<span class="tl">{w}</span><span class="th">{g}</span><span class="sr"> (opens in a new tab)</span></a></li>'
            for h, i, w, g in items) + "</ul>"

    def sources(keys):
        items = "".join(f"<li>{ext(*S[k])}</li>" for k in keys)
        return (f'<section aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ul class="src">{items}</ul>'
                f'<p class="checked">Checked {CHECKED}.</p></section>')

    def nextup(n):
        if n < len(PAGES):
            nx = PAGES[n]
            return (f'<nav class="nextup rg-brain" aria-label="Next up"><a class="nx" href="{nx[0]}.html">'
                    f'<small>Part {n + 1} of {len(PAGES)}</small><b>{nx[2]}</b>{ic("bigarrow")}</a>'
                    f'<a class="all" href="index.html">AI for real work: all parts</a></nav>')
        return (f'<nav class="nextup rg-brain" aria-label="Next up"><a class="nx" href="index.html">'
                f'<small>That&rsquo;s all {len(PAGES)} parts</small><b>Back to the start</b>{ic("bigarrow")}</a></nav>')

    def tensec(what, todo):
        return (f'<section class="tensec rg-brain" aria-labelledby="q-h"><h2 id="q-h">In 10 seconds</h2>'
                f'<p><strong>What it is:</strong> {what}</p><p><strong>What to do:</strong> {todo}</p></section>')

    def tryit(prompt, label="Try typing this"):
        return (f'<div class="ai-try"><p class="ai-try-h">{ic("keyboard")}<span>{label}</span></p>'
                f'<p class="ai-prompt">&ldquo;{prompt}&rdquo;</p></div>')

    def checkit(text, label="Check it:"):
        return f'<p class="ai-check">{ic("search")}<span><strong>{label}</strong> {text}</span></p>'

    def use(a, i, t, what, steps, prompt, check):
        lis = "".join(f"<li>{s}</li>" for s in steps)
        return (f'<section aria-labelledby="{a}" class="ai-use"><h2 id="{a}">{ic(i)} {t}</h2><p>{what}</p>'
                f'<ol class="ai-steps">{lis}</ol>{tryit(prompt)}{checkit(check)}</section>')

    def jump(slug):
        return '<ul class="tiles">' + "".join(
            f'<li><a class="tile" href="#{a}"><span class="pic">{ic(i)}</span><span class="tl">{t}</span></a></li>'
            for a, i, t, *_ in USES[slug]) + "</ul>"

    def part(n, slug, title, desc, h1, lead, body, src):
        URLS.append(page(f"{DIR}/{slug}.html", f"{title} | AI for real work | Earth Rules", desc,
                         f"{KICKER} · PART {n} OF {len(PAGES)}", h1, lead, body + nextup(n) + sources(src),
                         crumbs=crumb0 + [(PAGES[n - 1][2], f"https://earthrules.org/{DIR}/{slug}.html")]))

    rules4 = checklist([
        ("chat_q", "<strong>Ask well.</strong> Say who you are, what you need, what it should know, and how you want the answer."),
        ("search", "<strong>Check it.</strong> AI says wrong things with total confidence. Check every date, dollar amount, name and rule."),
        ("lock", "<strong>Keep it private.</strong> Cover Social Security, account and case numbers. Never type a password."),
        ("yes", "<strong>You decide.</strong> You sign it, you send it, you're responsible for it. AI is a helper, not a boss."),
    ])
    rules_box = (f'<section aria-labelledby="r4-h" class="panel"><h2 id="r4-h">{ic("shield")} The four rules</h2>{rules4}'
                 f'<p><a href="{{P}}{DIR}/ask.html">How to do each one</a>.</p></section>')

    # ---------- hub ----------
    top = [("paperwork", "letter", "document", "Read a letter"), ("paperwork", "bill", "medical", "Check a bill"),
           ("paperwork", "forms", "idcard", "Fill out a form"), ("paperwork", "appeal", "rights_legal", "Write an appeal"),
           ("money", "budget", "dollar", "Make a budget"), ("money", "prices", "store", "Compare prices"),
           ("money", "scam", "siren", "Is it a scam?"), ("work", "resume", "work_school", "Fix a resume"),
           ("work", "summarize", "book", "Sum up a meeting"), ("learn", "tutor", "school", "Learn anything"),
           ("learn", "fixit", "wrench", "Fix something"), ("learn", "translate", "language", "Translate"),
           ("life", "meals", "food", "Plan meals"), ("life", "doctor", "medical", "Doctor visit"),
           ("life", "hard", "heart", "Say something hard"), ("access", "describe", "camera", "Describe a picture")]
    top_tiles = '<ul class="tiles">' + "".join(
        f'<li><a class="tile" href="{{P}}{DIR}/{p}.html#{a}"><span class="pic">{ic(i)}</span><span class="tl">{t}</span></a></li>'
        for p, a, i, t in top) + "</ul>"
    part_tiles = '<ol class="tiles bz-path">' + "".join(
        f'<li><a class="tile" href="{{P}}{DIR}/{p[0]}.html"><span class="pic">{ic(p[1])}</span><span class="tl">{n}. {p[2]}</span>'
        f'<span class="th">{p[3]}</span></a></li>' for n, p in enumerate(PAGES, 1)) + "</ol>"
    stats = ('<ul class="ai-stats">'
             '<li><b>49%</b>of U.S. adults use AI chatbots, up from 33% in 2024 (Pew Research Center, February 2026).</li>'
             '<li><b>Nearly 80%</b>of ChatGPT conversations are about getting advice, finding information or writing (National Bureau of Economic Research, 2025).</li>'
             '<li><b>Over 70%</b>of those conversations have nothing to do with work (same study).</li>'
             '<li><b>45%</b>of AI answers about the news had at least one significant problem in a test by 22 public broadcasters (European Broadcasting Union and BBC, 2025).</li></ul>')
    who = ext_tiles([
        ("https://guide.vethomeguard.org/", "veterans", "Veteran or military family", "Veteran Resource Guide"),
        ("https://mobilitytalk.org/", "equipment", "Living with a disability", "Mobility Talk"),
        ("https://www.yogamomtalk.com/", "children", "Mom or parent", "Yoga Mom Talk"),
        ("https://afromaps.org/", "independent_living", "Black, or building Black community", "Afromaps"),
        ("https://ninas-map.com/", "map_pin", "Native American or Indigenous", "Nina's Map"),
    ])
    hub = f"""{tensec("AI chat tools like ChatGPT, Gemini, Claude and Copilot can do much more than make pictures and poems. Most of what people use them for is everyday help: figuring out what to do, finding answers, and writing. They read the letter you don't understand, check the bill, build the budget, fix the resume and teach you nearly anything.",
                      "Pick one chore you hate from the pictures below. Try it this week with a free AI app. Follow the four rules.")}
<section aria-labelledby="top-h"><h2 id="top-h">What it can do for you</h2><p class="lead2">The everyday jobs that cover most people. Tap one to see how.</p>{top_tiles}</section>
{rules_box}
<section aria-labelledby="st-h"><h2 id="st-h">{ic("chart")} How people really use it</h2>{stats}
<p>So the big uses are practical, not artsy. They're also the places where a wrong answer can cost you, which is why checking matters.</p></section>
<section aria-labelledby="pt-h"><h2 id="pt-h">The whole guide</h2><p class="lead2">Start with part 1, or jump to what you need.</p>{part_tiles}</section>
<section aria-labelledby="fr-h"><h2 id="fr-h">{ic("dollar")} The free versions are enough</h2>
<p>Every big AI assistant has a free version, and the free versions handle everything in this guide. Pay only if you hit a limit you can't live with. To see which one is good at what, read <a href="{{P}}{DIR}/compare.html">which AI for what</a>.</p></section>
<section aria-labelledby="mw-h"><h2 id="mw-h">Help made for you</h2><p class="lead2">Free guides, each made for one group of people.</p>{who}</section>
{sources(["nber", "pew", "ebu", "zapier"])}
"""
    URLS.append(page(HUB, "AI for real work: what AI can actually do for you, and how | Earth Rules",
                     "AI chat tools can read your mail, check a bill, build a budget, fix a resume, fill out forms, translate and teach you almost anything. "
                     "How to do each one, real examples, and outside tests of which AI is best at what.",
                     "EARTH RULES · BRAIN", "AI for real work.",
                     "More than pictures and poems: the everyday jobs AI can help with, how to ask, and how to check it.", hub))

    # ---------- part 1: ask, check, private ----------
    ask_body = f"""{tensec("AI works like a fast, well-read helper that has never met you and sometimes makes things up. How you ask, how you check, and what you keep to yourself decide whether it helps or hurts.",
                          "Use the four parts of a good ask. Check anything that matters. Cover private numbers. Make the final call yourself.")}
<section aria-labelledby="a1"><h2 id="a1">{ic("chat_q")} Ask well: the four parts</h2>
<p>Google's own advice for its AI comes down to four things. You don't need all four every time, but a few go a long way.</p>
<ol class="ai-steps"><li><strong>Who you are.</strong> &ldquo;I'm a veteran,&rdquo; &ldquo;I'm a single mom,&rdquo; &ldquo;I've never done my own taxes.&rdquo;</li>
<li><strong>What you need.</strong> One clear job: explain, compare, write, list, plan, teach.</li>
<li><strong>What it should know.</strong> Paste the letter, the bill, the posting. Say your state. Say your budget.</li>
<li><strong>How you want it.</strong> &ldquo;In plain words,&rdquo; &ldquo;a short list,&rdquo; &ldquo;a table,&rdquo; &ldquo;under 100 words,&rdquo; &ldquo;one step at a time.&rdquo;</li></ol>
{tryit("I'm a veteran in Ohio who has never applied for property tax help. Explain what the homestead exemption is, whether I might qualify, and what to do first. Plain words, short list.", "All four parts together")}</section>
<section aria-labelledby="a2"><h2 id="a2">{ic("reuse")} Keep talking to it</h2>
<p>The first answer is a draft. The magic is in the follow-up.</p>
{checklist([("chat_q", "&ldquo;Ask me questions first.&rdquo; It will ask what it needs instead of guessing."),
             ("sliders", "&ldquo;Shorter.&rdquo; &ldquo;Simpler.&rdquo; &ldquo;Friendlier.&rdquo; &ldquo;More firm.&rdquo;"),
             ("search", "&ldquo;What did you leave out?&rdquo; &ldquo;What could go wrong?&rdquo;"),
             ("differs", "&ldquo;Give me three different versions.&rdquo;"),
             ("book", "&ldquo;Explain that like I'm new to this.&rdquo;")])}</section>
<section aria-labelledby="a3"><h2 id="a3">{ic("search")} Check it</h2>
<p>AI can say false things with total confidence. When 22 public broadcasters tested AI assistants on the news, 45% of answers had at least one significant problem, and 31% had serious problems with their sources. A consumer group's test of money, legal and health questions found repeated mistakes in every tool it tried.</p>
{checklist([("document", "<strong>Check numbers against the original.</strong> Dates, dollar amounts, deadlines, names."),
             ("link", "<strong>Ask for sources, then open them.</strong> Trust the official page over the AI's summary of it."),
             ("phone", "<strong>Use phone numbers and addresses from the letter or the official site,</strong> never from the AI."),
             ("differs", "<strong>For anything big, get a second opinion.</strong> Ask another AI, and ask a real person who knows."),
             ("no", "<strong>Watch for too-perfect answers.</strong> A made-up court case, rule or quote can look real.")])}</section>
<section aria-labelledby="a4"><h2 id="a4">{ic("lock")} Keep it private</h2>
<p>A 2025 Stanford study of six big AI companies found all six use people's chats to train their AI by default. Some keep chats with no end date, and some let staff read them.</p>
{checklist([("no", "<strong>Never type:</strong> passwords, Social Security numbers, full bank or card numbers, medical record numbers."),
             ("idcard", "<strong>Cover before you photograph:</strong> case numbers, account numbers, your birth date."),
             ("peer_support", "<strong>Leave out other people's private business</strong> unless it's needed and they'd be OK with it."),
             ("sliders", "<strong>Turn off training</strong> in the app's settings where it lets you, and use a temporary chat for private things."),
             ("lock", "<strong>At work, follow your employer's rules</strong> about what can go into AI tools.")])}
<p>More on <a href="{{P}}passwords-privacy.html">passwords and privacy</a>.</p></section>
<section aria-labelledby="a5"><h2 id="a5">{ic("yes")} You decide</h2>
<p>AI drafts, explains and organizes. You decide. Your name goes on the form, the letter and the email, so you're the one who answers for it.</p>
{checklist([("rights_legal", "It is not your lawyer. For court, contracts or anything with real stakes, call legal aid or a lawyer."),
             ("medical", "It is not your doctor. Ask your doctor or pharmacist before you change any medicine. In an emergency, call 911."),
             ("dollar", "It is not your accountant or financial adviser. Check money moves with the source."),
             ("veterans", "For VA claims, accredited Veterans Service Organization reps help for free.")])}</section>
<section aria-labelledby="a6"><h2 id="a6">{ic("siren")} Scammers use AI too</h2>
<p>Fake voices of family members, fake videos and perfect-looking scam emails are now easy to make. See <a href="{{P}}ai-fakes.html">AI fakes</a> and <a href="{{P}}scams.html">scams</a>.</p></section>"""
    part(1, "ask", "Ask, check, keep it private: how to use AI well",
         "The four rules for using AI chat tools: how to ask so you get a useful answer, how to check it, what never to type, and why you stay in charge.",
         "Ask, check, keep it private.", "Four rules that make AI helpful instead of risky.", ask_body,
         ["prompts", "ebu", "which", "stanford", "varep"])

    # ---------- parts 2 to 7: the uses ----------
    meta = {
        "paperwork": ("Paperwork: use AI to read letters, check bills, understand leases and write appeals",
                      "How to use AI to read a confusing letter, check a medical bill, understand a lease, fill out a form and write an appeal, with what to type and how to check it.",
                      "Paperwork.", "Letters, bills, leases, forms and appeals, in plain words.",
                      "Paperwork is where AI saves regular people the most time and stress. It turns official language into plain words and helps you write back.",
                      "Pick the paper that's bothering you. Cover the private numbers. Ask what it says and what you have to do.",
                      ["ebu", "which", "stanford", "varep"]),
        "money": ("Money: use AI to build a budget, compare prices, understand loans and spot scams",
                  "How to use AI to sort your spending into a budget, compare plans and quotes, work out what a loan really costs, check a suspicious text and understand tax forms.",
                  "Money.", "Budgets, prices, loans and scams, worked out for you.",
                  "AI is good at sorting, adding up and comparing, which is most of what money decisions need.",
                  "Start with last month's spending. Then use it before you sign up for anything.",
                  ["which", "stanford"]),
        "work": ("Work and business: use AI for resumes, interviews, meetings and spreadsheets",
                 "How to use AI to write a resume for a real job posting, practice an interview, sum up meetings, fix spreadsheets, write work emails and test a business idea.",
                 "Work and business.", "Jobs, meetings, spreadsheets and starting something of your own.",
                 "At work, AI takes the slow parts: the first draft, the summary, the formula, the practice run.",
                 "Pick the task you put off the most and try it there first.",
                 ["nber", "zapier"]),
        "learn": ("Learn and look things up: AI as a tutor, a researcher and a translator",
                  "How to use AI as a patient tutor, figure out how to fix things, research with sources, translate letters and understand both sides of an issue.",
                  "Learn and look things up.", "A tutor that never gets tired, research you can check, and translation.",
                  "AI can teach you nearly anything one step at a time, and it never gets tired of your questions.",
                  "Ask it to quiz you, not just tell you. For facts, use one that shows its sources and open them.",
                  ["tutor", "ebu", "which"]),
        "life": ("Everyday life: use AI to plan meals, trips, doctor visits and hard conversations",
                 "How to use AI to plan a week of meals on a budget, plan a trip or a move, get ready for a doctor visit, say something hard kindly, break big jobs into steps and fix tech problems.",
                 "Everyday life.", "Meals, trips, doctor visits, hard talks and the jobs you keep putting off.",
                 "Most AI use has nothing to do with work. It's dinner, trips, family and the stuff on your to-do list.",
                 "Try one of these tonight. Give it the details that matter to you: budget, people, limits.",
                 ["nber"]),
        "access": ("Access: AI that reads aloud, describes pictures and makes hard writing simple",
                   "How AI helps blind and low-vision people, people who struggle to read or type, and people whose brains work differently: picture descriptions, voice, simple writing and getting organized.",
                   "Access.", "Read aloud, describe pictures, make it simple, get organized.",
                   "For people with disabilities, low reading skills or a brain that works differently, AI can be a pair of eyes, a reader and an organizer.",
                   "Try voice mode in any AI phone app. If you're blind or low-vision, try the free Be My Eyes app.",
                   ["bemyai"]),
    }
    for n, slug in enumerate(["paperwork", "money", "work", "learn", "life", "access"], 2):
        title, desc, h1, lead, what, todo, src = meta[slug]
        body = (tensec(what, todo) + f'<section aria-labelledby="j-h"><h2 id="j-h">Jump to</h2>{jump(slug)}</section>'
                + "".join(use(*u) for u in USES[slug])
                + f'<section aria-labelledby="w-h"><h2 id="w-h">{ic("peer_support")} See it done</h2><p>Real-life what-ifs, step by step, are in <a href="examples.html">watch it done</a>. '
                  f'The rules for asking and checking are in <a href="ask.html">part 1</a>.</p></section>')
        part(n, slug, title, desc, h1, lead, body, src)

    # ---------- part 8: examples ----------
    ex_tiles = '<ul class="tiles">' + "".join(
        f'<li><a class="tile" href="#{a}"><span class="pic">{ic(i)}</span><span class="tl">{_cap(t.replace("What if ", "").rstrip("?"))}</span></a></li>'
        for a, i, t, *_ in EXAMPLES) + "</ul>"

    def story(a, i, t, who_, steps, more):
        lis = ""
        for label, text in steps:
            if label in ("Typed", "Said") and text.startswith(("Explain", "Go ", "I'm", "Compare", "Sort", "Here", "Turn", "Translate", "Help")):
                lis += f'<li><strong>{label}:</strong>{tryit(text, "What they typed")}</li>'
            else:
                lis += f"<li><strong>{label}:</strong> {text}</li>"
        return (f'<section aria-labelledby="{a}" class="ai-use"><h2 id="{a}">{ic(i)} {t}</h2>'
                f'<p class="ai-who">{ic("peer_support")}<span>{who_}</span></p><ol class="ai-story">{lis}</ol>'
                f'<p><a href="{more}">How to do this yourself</a>.</p></section>')

    ex_body = (tensec("Twelve everyday situations, each showing a person using AI step by step: what they typed, what came back, what they checked, and what they did next.",
                      "Find the one closest to your life. Copy what they typed and change it to fit you.")
               + f'<p class="ai-note">These people are made up. Their problems are common ones, and the steps are ones anyone can follow with a free AI app.</p>'
               + f'<section aria-labelledby="ex-h"><h2 id="ex-h">Pick a situation</h2>{ex_tiles}</section>'
               + "".join(story(*e) for e in EXAMPLES))
    part(8, "examples", "Watch it done: real-life examples of using AI, step by step",
         "Twelve everyday what-ifs: a letter says you owe money, a hospital bill looks wrong, a VA claim statement, a budget, a resume after a layoff, "
         "the GED, a broken faucet, translation and more, each step by step.",
         "Watch it done.", "Twelve what-ifs, step by step: what they typed, what came back, what they checked.", ex_body,
         ["varep", "bemyai"])

    # ---------- part 9: compare ----------
    pick_rows = "".join(f'<tr><th scope="row">{w}</th><td><strong>{p}</strong></td><td>{s}</td></tr>' for w, p, s in PICKS)
    pick_table = (f'<div class="tablewrap"><table><caption>Which AI reviewers point to, by job</caption>'
                  f'<thead><tr><th scope="col">If you mostly want</th><th scope="col">Reviewers point to</th><th scope="col">Who says so</th></tr></thead>'
                  f'<tbody>{pick_rows}</tbody></table></div>')

    def tool_card(name, maker, line, good, bad, free, paid):
        g = "".join(f'<li>{ic("yes")}<span><strong>Good:</strong> {x}</span></li>' for x in good)
        b = "".join(f'<li>{ic("no")}<span><strong>Watch out:</strong> {x}</span></li>' for x in bad)
        return (f'<div class="card ai-tool"><h3>{name}</h3><p class="ai-maker">By {maker}. {line}</p><ul class="check">{g}{b}</ul>'
                f'<p class="ai-price"><strong>Free version:</strong> {free}. <strong>Paid from:</strong> {paid}.</p></div>')

    cards = '<div class="grid">' + "".join(tool_card(*t) for t in TOOLS) + "</div>"
    cmp_body = f"""{tensec("There is no single best AI. Each one is better at some jobs, and they all make mistakes. This page shows what independent testers, reviewers and surveys found, not our opinion.",
                          "Pick by the job you need done, using the table below. Try two free ones on the same question and keep the one that helps you more.")}
<p class="ai-note">Earth Rules isn't paid by any AI company. These tools change every few months, so this page names the apps, not their version numbers. Everything here was read on {CHECKED}.</p>
<section aria-labelledby="c1"><h2 id="c1">{ic("yes")} Which one for which job</h2>
<p>What three outside reviewers (Zapier, TechTarget and eWeek) and one consumer test (Which?) say each tool is best at.</p>{pick_table}</section>
<section aria-labelledby="c2"><h2 id="c2">{ic("chart")} Who uses what</h2>
{bars("Share of U.S. adults who say they use each chatbot", PEW_USE, "%", 50, "Pew Research Center survey of U.S. adults, February 17 to 23, 2026. Use of ChatGPT drops with age: 61% of adults under 30 use it, and 19% of those 65 and older.", "Chatbot", "Adults who use it")}
<p>Overall, 49% of U.S. adults now use an AI chatbot, up from 33% in 2024.</p></section>
<section aria-labelledby="c3"><h2 id="c3">{ic("heart")} Which one people like best</h2>
{bars("Which AI tool U.S. users like using the most", YG_PREF, "%", 40, "YouGov, U.S. adults who used AI in the past 30 days, July 2026. ChatGPT's share fell 5.9 points since February while Gemini's rose 6.8.", "AI tool", "Picked as favorite")}
{bars("How satisfied users are with each assistant (higher is better)", YG_SAT, "", 60, "YouGov satisfaction scores among current and former users, March to July 2026, mostly in the United Kingdom, as reported by TechRadar.", "AI tool", "Satisfaction score")}
<p>The most used tool isn't the one its users are most satisfied with. Being built into apps people already have, like Google's and Microsoft's, brings a lot of users on its own.</p></section>
<section aria-labelledby="c4"><h2 id="c4">{ic("search")} Which one gets it right</h2>
{bars("Seen as accurate: share of U.S. users who call each tool accurate, minus the share who call it inaccurate", YG_ACC, "", 40, "YouGov, February to July 2026. This measures what people think, not a test. Among only the people who know Claude, its score is 24.3.", "AI tool", "Net accuracy score")}
{bars("AI answers about the news with at least one significant problem (lower is better)", [("All four assistants tested", 45), ("Gemini", 76)], "%", 100, "European Broadcasting Union and BBC: journalists at 22 public broadcasters in 18 countries checked more than 3,000 answers from ChatGPT, Copilot, Gemini and Perplexity. The study broke out only Gemini.", "Tested", "Answers with a significant problem")}
<p>In a separate consumer test by Which?, of 40 everyday money, legal, health and travel questions, Perplexity scored highest and Meta AI lowest, with ChatGPT second-lowest. Every tool made repeated factual mistakes, and ChatGPT and Copilot missed a mistake planted in the question. Claude wasn't in either test.</p></section>
<section aria-labelledby="c5"><h2 id="c5">{ic("peer_support")} Head-to-head votes</h2>
{bars("Top 10 models in LMArena's everyday chat leaderboard, by company", ARENA_TOP10, "", 10, "LMArena, where people compare two anonymous answers side by side and vote for the better one; 9.2 million votes, updated November 22, 2026. The top 10 scores sit within about 2% of each other, and the leaders are often the paid versions. No OpenAI model was in the top 10 that day.", "Company", "Models in the top 10")}</section>
<section aria-labelledby="c6"><h2 id="c6">{ic("sliders")} Pros and cons of each</h2><p class="lead2">From the reviewers and tests above. Prices from Zapier, December 2026; check the company's site before you pay.</p>{cards}</section>
<section aria-labelledby="c7"><h2 id="c7">{ic("reuse")} How to pick for yourself</h2>
<ol class="ai-steps"><li>Start with the free one already in your life: Gemini if you use Gmail or Android, Copilot if you use Windows or Microsoft 365, Meta AI if you live in Facebook or WhatsApp.</li>
<li>Ask two free tools the same real question from this guide.</li>
<li>Keep the one whose answer you could check and actually use.</li>
<li>For research and facts, use one that shows its sources, and open them.</li></ol></section>"""
    part(9, "compare", "Which AI for what: ChatGPT, Gemini, Claude, Copilot and more compared",
         "Outside tests, surveys and reviews of the major AI assistants: who uses what, which people like best, which gets it right, which is best at "
         "writing, research, Google or Microsoft apps, with charts and pros and cons.",
         "Which AI for what.", "What independent tests, surveys and reviewers say each AI assistant is good and bad at.", cmp_body,
         ["pew", "pew2", "yougov", "sat", "arena", "ebu", "which", "zapier", "techtarget", "eweek"])
