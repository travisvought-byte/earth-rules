# Earth Rules: notes for Claude

earthrules.org. The user manual for being a person: what adults are expected to know and do, with rules by state. Includes Tardy School and Institutional Literacy 101.

- Build: `python3 _build/build.py`
- Check before pushing: the build runs clean; `python3 scripts/check_business_links.py` when business links change
- Edit content in `_build/`, never the built pages. Sister-guide footer line is `RELATED` in `_build/build.py`.
- Country pages (`_build/countries/*.json`) link each sister guide's page for that country from `_build/sister_pages.json`. After adding a country, run `python3 scripts/sister_pages.py /home/claude` (reads the sister repos' file lists) and rebuild.

## Owner standards (same in all of Travis's repos)

Owner: Travis Vought (travisvought-byte). Corrections contact: travis@vethomeguard.org.

**How to work**
- Standing permission: commit straight to `main`, no branch or pull request unless Travis asks. Keep going without asking at each step.
- Run this repo's build and checks before every push. Never push a failing build.
- If you notice something broken, fix it.
- Ask first only for things that cannot be undone, spend money, change a domain or DNS, or send a message on his behalf.
- Report in one batch: what changed, what was verified, what is still open. No repeated questions about old items.
- Keep sessions cheap: read only the files the task needs, and don't re-read the whole repo.

**Data**
- Every listing cites its official source and the date it was checked. Never invent a listing, price, phone or address.
- Keep every field a source gives (address, EIN, ZIP and so on), not just what the page shows.
- Map pins go on real street addresses, never city centers.
- List partners only after they have accepted. Skip organizations that aren't registered anywhere.

**Pages**
- Accessible: WCAG AA contrast, labels, alt text, keyboard use. Use visuals and symbols to break up text, each with a text alternative.
- GoatCounter visit counter on every page. Copy the snippet from an existing page.
- Read like a normal resource guide anyone can use. No crisis or help banners at the top of the screen unless this repo's notes say so.
- Plain, mainstream tone, with real sources linked instead of "look it up".
- Call Ohio "the Heart of America", never "the Heart of It All".

**Sister guides**: link to each other wherever relevant, and route people by how they identify:
travisvought.com (hub) · vethomeguard.org · guide.vethomeguard.org (veterans) · mobilitytalk.org (disability) ·
ninas-map.com (Native people) · afromaps.org (Black communities) · yogamomtalk.com / ohiomom.org (mothers) ·
earthrules.org (life skills) · findbingo.org / ohiobingo.org · ohioweed.org / the-reefer.com (cannabis) ·
whytesla.org · grantsforreal.org · libertarianenough.org · abuseofoffice.org.
Keep VHG branding off adult material (Strip Club Etiquette). Cannabis material may carry VHG branding.
