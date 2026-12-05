"""Voices Earth Rules pages with ElevenLabs, so "Read aloud" plays a natural voice instead of the browser's own.

The ElevenLabs key lives in travisvought-byte/vhg-veteran-resident-guide, so its Narrate Earth Rules workflow runs this
script on a fresh copy of this repo and keeps the clips on that repo's voices/earth-rules branch; this repo's Copy voice
clips workflow (.github/workflows/voices-copy.yml) brings them into assets/audio here. For each page with a Read aloud button it takes the
text the button reads (assets/read.js: the title, the line under it, then the page's headings, paragraphs, list items and
table cells, skipping the footer, the Sources section and the email sign-up) and cuts it at each section heading. Each
section becomes one MP3 in assets/audio/, named by a hash of the voice, model and text, so a section that hasn't changed
is never voiced again and an edit only re-voices the section it touched. assets/audio/manifest.json lists each page's
clips in order; read.js plays them when a page has every clip, and the browser's voice otherwise.

Before voicing anything it reads how many characters the ElevenLabs plan has left and stops before it would go past them,
keeping a reserve. Pages are done whole, in PRIORITY order, then the rest alphabetically. Without ELEVENLABS_API_KEY it
does nothing.

    python3 _build/narrate.py            # voice what's missing
    python3 _build/narrate.py --plan     # show what it would voice; no API calls

Settings from the environment: ELEVENLABS_API_KEY, ELEVENLABS_VOICE_ID (optional; otherwise the first of VOICE_NAMES on
the account), ELEVENLABS_MODEL (default eleven_multilingual_v2; Turbo and Flash models cost half a credit a character),
NARRATE_RESERVE (credits to leave unused; default 2000), NARRATE_MAX (most characters to voice in one run; default no
limit), NARRATE_MINUTES (start no new page after this many minutes; default no limit) and NARRATE_AUDIO_DIR (where the clips and manifest go; default assets/audio).
"""
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIO = Path(os.environ.get('NARRATE_AUDIO_DIR') or ROOT / 'assets/audio')
MANIFEST = AUDIO / 'manifest.json'
API = 'https://api.elevenlabs.io/v1'
FORMAT = 'mp3_44100_64'
VOICE_NAMES = ['Brian', 'Chris', 'Eric', 'Sarah']
FALLBACK_VOICE = 'nPczCjzI2devNBz1zQrb'  # Brian, an ElevenLabs premade voice
SETTINGS = {'stability': 0.5, 'similarity_boost': 0.75, 'style': 0.0, 'speed': 0.97}
CHUNK = 4500
# The front doors first, then the topics people reach most from them.
PRIORITY = ['index.html', 'help.html', 'tardy-school/index.html', 'basics.html', 'calendar.html', 'explore.html',
            'phone-calls.html', 'taxes.html', 'credit.html', 'money.html', 'work.html', 'moving.html', 'car.html',
            'checkups.html', 'scams.html', 'papers.html', 'voting.html', 'rights/index.html', 'rights/police.html',
            'legal-ages.html', 'first-aid.html', 'go-bag.html', 'grief.html', 'friends.html', 'learn-why-first.html',
            'men/index.html', 'institutional-literacy/index.html', 'about.html']

# A heading is followed by a short silence, so it doesn't run straight into the text under it (read.js leaves the same
# pause in the browser voice). ElevenLabs' break tag works on Multilingual v2, Turbo and Flash.
BREAK = {'h1': ' <break time="1.0s" />', 'h2': ' <break time="1.0s" />', 'h3': ' <break time="0.8s" />'}
READ = {'h2', 'h3', 'p', 'li', 'caption', 'th', 'td'}
NEST = {'li', 'p', 'td', 'th'}
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr', 'use'}


class Page(HTMLParser):
    """Collects what read.js reads, grouped into sections that start at each h2."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []      # dicts: tag, cls, id, drop (text not read), root (index of the reading item it belongs to)
        self.items = []      # [kind, text] in page order; kind is 'h1', 'lead', 'h2', 'h3' or 'text'
        self.h1 = None
        self.lead = None
        self.skip_sections = []  # stack positions of <section>s that hold the Sources heading

    def _in(self, tag):
        return any(s['tag'] == tag for s in self.stack)

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        a = dict(attrs)
        cls = set((a.get('class') or '').split())
        parent = self.stack[-1] if self.stack else None
        drop = bool(parent and parent['drop']) or tag in ('svg', 'script', 'style') or bool(cls & {'sr', 'cite'})
        node = {'tag': tag, 'cls': cls, 'id': a.get('id'), 'drop': drop, 'item': parent['item'] if parent else None,
                'hidden_section': bool(parent and parent['hidden_section']) or 'email-signup' in cls}
        if tag == 'h1' and self.h1 is None:
            self.items.append(['h1', ''])
            self.h1 = node['item'] = len(self.items) - 1
        elif tag == 'p' and self.lead is None and self._in('header') and not self._in('main'):
            self.items.append(['lead', ''])
            self.lead = node['item'] = len(self.items) - 1
        elif (tag in READ and self._in('main') and not self._in('footer') and not node['hidden_section']
              and not any(s['tag'] in NEST for s in self.stack)):
            self.items.append([tag if tag in ('h2', 'h3') else 'text', ''])
            node['item'] = len(self.items) - 1
            if a.get('id') == 'src-h':
                self.items[-1][0] = 'sources'
        self.stack.append(node)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]['tag'] == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        if self.stack and not self.stack[-1]['drop'] and self.stack[-1]['item'] is not None:
            self.items[self.stack[-1]['item']][1] += data


def clean(t):
    return re.sub(r'\s+', ' ', t).strip()


def sentence(t):
    return t if re.search(r'[.!?:;]["\'”’)]*$', t) else t + '.'


def sections(html):
    """The page's text as read aloud, as a list of sections, each a list of lines. The Sources section and anything
    after its heading within that section are left out, as read.js does."""
    p = Page()
    p.feed(html)
    out, cur, skipping = [], [], False
    for kind, text in p.items:
        text = clean(text)
        if kind == 'sources':
            skipping = True
            continue
        if kind == 'h2':
            skipping = False
            if cur:
                out.append(cur)
            cur = []
        if skipping or not text:
            continue
        cur.append(sentence(text) + BREAK.get(kind, ''))
    if cur:
        out.append(cur)
    return out


def call(path, key, body=None, raw=False):
    req = urllib.request.Request(API + path, headers={'xi-api-key': key, 'Accept': 'audio/mpeg' if raw else 'application/json'})
    if body is not None:
        req.data = json.dumps(body).encode()
        req.add_header('Content-Type', 'application/json')
    for wait in (5, 20, 60, None):  # a few tries for a dropped connection, a timeout or a busy server
        try:
            with urllib.request.urlopen(req, timeout=300) as resp:
                data = resp.read()
            return data if raw else json.loads(data)
        except urllib.error.HTTPError as err:
            if wait is None or err.code not in (429, 500, 502, 503, 504):
                raise
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if wait is None:
                raise
        time.sleep(wait)


def pick_voice(key, manifest):
    if os.environ.get('ELEVENLABS_VOICE_ID'):
        return os.environ['ELEVENLABS_VOICE_ID'].strip(), 'your chosen voice'
    if manifest.get('voice_id'):
        return manifest['voice_id'], manifest.get('voice') or 'the earlier voice'
    try:
        voices = call('/voices', key).get('voices', [])
    except urllib.error.HTTPError as err:
        print(f"Couldn't list voices ({err.code}); using Brian, a premade voice.")
        return FALLBACK_VOICE, 'Brian'
    for name in VOICE_NAMES:
        for v in voices:
            if v.get('name', '').split(' ')[0] == name:
                return v['voice_id'], name
    return FALLBACK_VOICE, 'Brian'


def left_this_period(key):
    try:
        sub = call('/user/subscription', key)
        return sub['character_limit'] - sub['character_count']
    except (urllib.error.HTTPError, KeyError, TypeError) as err:
        print(f"Couldn't read the plan's character count ({getattr(err, 'code', err)}).")
        return None


def credits_per_char(model):
    """ElevenLabs bills Flash and Turbo models at half a credit a character, the others at one."""
    return 0.5 if ('turbo' in model or 'flash' in model) else 1.0


def usable_model(key, model):
    """The model asked for if the account can use it for speech, else eleven_multilingual_v2, with its credits per
    character as ElevenLabs lists it (credits_per_char when the list doesn't say)."""
    try:
        models = {m['model_id']: m for m in call('/models', key) if m.get('can_do_text_to_speech')}
    except (urllib.error.URLError, TimeoutError, ConnectionError, KeyError, TypeError):
        return model, credits_per_char(model)
    if models and model not in models and 'eleven_multilingual_v2' in models:
        print(f'::notice title=ElevenLabs model::{model} is not available, using eleven_multilingual_v2')
        model = 'eleven_multilingual_v2'
    rate = (models.get(model, {}).get('model_rates') or {}).get('character_cost_multiplier')
    return model, float(rate) if isinstance(rate, (int, float)) and rate > 0 else credits_per_char(model)


def chunks(text):
    parts, cur = [], ''
    for para in text.split('\n\n'):
        if cur and len(cur) + 2 + len(para) > CHUNK:
            parts.append(cur)
            cur = para
        else:
            cur = f'{cur}\n\n{para}' if cur else para
    if cur:
        parts.append(cur)
    return parts


def voice_text(text, key, voice, model):
    audio, parts = b'', chunks(text)
    for i, part in enumerate(parts):
        body = {'text': part, 'model_id': model, 'voice_settings': SETTINGS}
        if i:
            body['previous_text'] = parts[i - 1][-500:]
        if i + 1 < len(parts):
            body['next_text'] = parts[i + 1][:500]
        audio += call(f'/text-to-speech/{voice}?output_format={FORMAT}', key, body, raw=True)
    return audio


def pages():
    found = sorted(p for p in ROOT.rglob('*.html')
                   if '.git' not in p.parts and '_build' not in p.parts and 'class="readaloud"' in p.read_text(errors='ignore'))
    rel = {p.relative_to(ROOT).as_posix(): p for p in found}
    first = [r for r in PRIORITY if r in rel]
    return [(r, rel[r]) for r in first + [r for r in rel if r not in first]]


def main():
    plan_only = '--plan' in sys.argv
    key = os.environ.get('ELEVENLABS_API_KEY', '').strip()
    if not key and not plan_only:
        print('::notice title=ElevenLabs::No ELEVENLABS_API_KEY secret is set in this repository, so nothing was voiced.')
        return
    model = os.environ.get('ELEVENLABS_MODEL') or 'eleven_multilingual_v2'
    reserve = int(os.environ.get('NARRATE_RESERVE') or 2000)
    cap = int(os.environ.get('NARRATE_MAX') or 0) or None
    manifest = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    if plan_only:
        voice, voice_name = manifest.get('voice_id', 'VOICE'), manifest.get('voice', 'planned')
    else:
        voice, voice_name = pick_voice(key, manifest)
        model, rate = usable_model(key, model)
    if manifest.get('voice_id') not in (None, voice) or manifest.get('model') not in (None, model):
        manifest = {}  # a new voice or model: every clip is made again
    files = manifest.get('files', {})
    old_pages = manifest.get('pages', {})

    plan = []  # (page, [(hash, text)])
    for rel, path in pages():
        secs = []
        for lines in sections(path.read_text(encoding='utf-8')):
            text = '\n\n'.join(lines)
            h = hashlib.sha256(f"{voice}|{model}|{json.dumps(SETTINGS, sort_keys=True)}|{text}".encode()).hexdigest()[:20]
            secs.append((h, text))
        plan.append((rel, secs))

    def missing(secs):
        return [(h, t) for h, t in secs if not (h in files and (AUDIO / f'{h}.mp3').exists())]

    todo_chars = sum(len(t) for _, secs in plan for h, t in {h: t for h, t in missing(secs)}.items())
    done_pages = sum(1 for _, secs in plan if secs and not missing(secs))
    print(f'{len(plan)} pages; {done_pages} fully voiced; {todo_chars:,} characters still to voice.')
    if plan_only:
        for rel, secs in plan[:40]:
            print(f'  {rel}: {sum(len(t) for _, t in secs):,} characters in {len(secs)} sections, '
                  f'{sum(len(t) for _, t in missing(secs)):,} to voice')
        return

    left = left_this_period(key)
    budget = None if left is None else int((left - reserve) / rate)
    if cap is not None:
        budget = cap if budget is None else min(budget, cap)
    if budget is not None:
        plan_left = 'unknown' if left is None else f'{left:,}'
        print(f'Budget for this run: {max(budget, 0):,} characters on {model} at {rate:g} credit each '
              f'({plan_left} credits left on the plan, {reserve:,} kept back).')
    AUDIO.mkdir(parents=True, exist_ok=True)
    spent, made, stopped = 0, 0, None
    minutes = float(os.environ.get('NARRATE_MINUTES') or 0)
    deadline = time.monotonic() + 60 * minutes if minutes > 0 else None
    for rel, secs in plan:
        if deadline and time.monotonic() > deadline:
            stopped = stopped or rel
            print('Time is up for this run; the rest waits for the next one.')
            break
        need = missing(secs)
        cost = sum(len(t) for _, t in {h: t for h, t in need}.items())
        if not need:
            continue
        if budget is not None and spent + cost > budget:
            stopped = rel
            continue  # a smaller page further down may still fit
        for h, t in need:
            if h in files and (AUDIO / f'{h}.mp3').exists():
                continue
            try:
                audio = voice_text(t, key, voice, model)
            except urllib.error.HTTPError as err:
                print(f'{rel}: ElevenLabs said {err.code}: {err.read().decode(errors="ignore")[:200]}')
                stopped = rel
                break
            except (urllib.error.URLError, TimeoutError, ConnectionError) as err:
                print(f'{rel}: could not reach ElevenLabs ({err}); the rest waits for the next run')
                stopped = rel
                break
            (AUDIO / f'{h}.mp3').write_bytes(audio)
            files[h] = len(t)
            spent += len(t)
            made += 1
        else:
            continue
        break

    # Keep only clips some page still uses.
    used = {h for _, secs in plan for h, _ in secs}
    for h in [h for h in files if h not in used]:
        files.pop(h)
        (AUDIO / f'{h}.mp3').unlink(missing_ok=True)
    pages_out = {rel: [h for h, _ in secs] for rel, secs in plan if secs and not missing(secs)}
    MANIFEST.write_text(json.dumps({'voice': voice_name, 'voice_id': voice, 'model': model, 'format': FORMAT,
                                    'pages': pages_out, 'files': dict(sorted(files.items()))},
                                   indent=1, ensure_ascii=False) + '\n')
    print(f'::notice title=Earth Rules voice::Voiced {made} sections, {spent:,} characters; '
          f'{len(pages_out)} of {len(plan)} pages now play the new voice.')
    if stopped:
        print(f'Some pages wait for more characters on the plan (first: {stopped}).')
    if spent:
        after = left_this_period(key)
        if after is not None:
            print(f'::notice title=ElevenLabs credits::used about {int(spent * rate):,} this run ({spent:,} characters); '
                  f'{after:,} left this period')
    if old_pages and set(old_pages) - set(pages_out):
        print(f'{len(set(old_pages) - set(pages_out))} pages changed and wait to be voiced again.')


if __name__ == '__main__':
    main()
