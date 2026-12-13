"""Construit dico.json : analyse morphologique en contexte de tout le russe du site.

Usage : python3 build_dico.py SITE_DIR
Lit SITE_DIR/index.html et SITE_DIR/data.js, ainsi que glosses.json (traductions)
à côté de ce script, et écrit SITE_DIR/dico.json.
"""
import json, re, subprocess, sys, asyncio, html
from pathlib import Path
from natasha import Segmenter, NewsEmbedding, NewsMorphTagger, MorphVocab, Doc
import pymorphy2 as pymorphy3

SITE = Path(sys.argv[1]).resolve()
HERE = Path(__file__).resolve().parent
WRE = re.compile(r"[А-Яа-яЁё]+(?:-[А-Яа-яЁё]+)*")

def norm(w): return w.lower().replace('ё', 'е')

# ---------- données du site ----------
DATA = json.loads(subprocess.check_output(['node', '-e',
    "global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify(window.RKI_DATA))",
    str(SITE / 'data.js')]))

# ---------- blocs statiques et dynamiques, lus dans la page ----------
async def harvest():
    from playwright.async_api import async_playwright
    out = set()
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        await pg.goto((SITE / 'index.html').as_uri())
        await pg.wait_for_timeout(400)
        out.update(await pg.evaluate('RKI_blocks()'))
        for i in range(len(DATA['T'])):
            await pg.evaluate(f'document.querySelector(\'#topicChips button[data-t="{i}"]\').click()')
            out.update(await pg.evaluate('RKI_blocks()'))
        for k in ['8', '9', '4', '3', '2']:
            await pg.evaluate(f'document.querySelector(\'#trChips button[data-s="{k}"]\').click()')
            out.update(await pg.evaluate('RKI_blocks()'))
        await b.close()
    return out

blocks = set(asyncio.run(harvest()))

# blocs générés à la volée, reconstruits ici comme la page les affiche
for cat, s, opts, e in DATA['Q']:
    ans = opts[0]
    disp = '∅' if ans.startswith('—') else ans
    blocks.add(s.replace('___', '…'))
    blocks.add(s.replace('___', disp))
    blocks.add(s.replace('___', ans) + ' — ' + e)
    blocks.add('Juste. ' + e)
    blocks.add('Non : ' + ans + '. ' + e)
    blocks.update(opts)
for g in DATA['GC']:
    blocks.update(g)
for name, y1, y2, f in DATA['P']:
    blocks.add(name)
    blocks.add('Когда ' + ('она родилась' if f else 'он родился') + ' и когда ' + ('умерла' if f else 'умер') + ' ?')

ORD = ["","первом","втором","третьем","четвёртом","пятом","шестом","седьмом","восьмом","девятом","десятом","одиннадцатом","двенадцатом","тринадцатом","четырнадцатом","пятнадцатом","шестнадцатом","семнадцатом","восемнадцатом","девятнадцатом"]
TORD = ["","","двадцатом","тридцатом","сороковом","пятидесятом","шестидесятом","семидесятом","восьмидесятом","девяностом"]
TC = ["","","двадцать","тридцать","сорок","пятьдесят","шестьдесят","семьдесят","восемьдесят","девяносто"]
HC = ["","сто","двести","триста","четыреста","пятьсот","шестьсот","семьсот","восемьсот","девятьсот"]
HO = ["","сотом","двухсотом","трёхсотом","четырёхсотом","пятисотом","шестисотом","семисотом","восьмисотом","девятисотом"]
def yr(y):
    th, r = y // 1000, y % 1000
    h, tu = r // 100, r % 100
    t, u = tu // 10, y % 10
    if r == 0: return 'тысячном' if th == 1 else 'двухтысячном'
    w = ['тысяча' if th == 1 else 'две тысячи']
    if tu == 0: w.append(HO[h]); return ' '.join(w)
    if h: w.append(HC[h])
    if tu < 20: w.append(ORD[tu])
    elif u == 0: w.append(TORD[t])
    else: w += [TC[t], ORD[u]]
    return ' '.join(w)
def cent(c): return ORD[c] if c < 20 else 'двадцатом' if c == 20 else 'двадцать ' + ORD[c - 20]
for name, y1, y2, f in DATA['P']:
    blocks.add(f"{'Она родилась' if f else 'Он родился'} в {yr(y1)} году и {'умерла' if f else 'умер'} в {yr(y2)} году.")
for y in range(1100, 2030):
    blocks.add(f"в {yr(y)} году · в {cent(-(-y // 100))} веке")
blocks.add('В каком году? В каком веке?')

blocks = [b for b in blocks if WRE.search(b)]
print(len(blocks), 'blocs avec du russe')

# ---------- analyse ----------
seg = Segmenter(); mt = NewsMorphTagger(NewsEmbedding()); mv = MorphVocab()
morph = pymorphy3.MorphAnalyzer()
KEEP = {'Case': None, 'Number': None, 'Gender': None, 'Tense': None, 'Person': None}

def feats_code(pos, f):
    v = []
    if f.get('Aspect') == 'Perf' and f.get('Tense') == 'Pres': f = dict(f); f['Tense'] = 'Fut'
    for k in ['Case', 'Gender', 'Number', 'Tense', 'Person']:
        if k in f: v.append(f[k])
    if f.get('VerbForm') in ('Inf', 'Part', 'Conv'): v.append(f['VerbForm'])
    if f.get('Mood') == 'Imp': v.append('Impv')
    if f.get('Variant') == 'Short': v.append('Short')
    if f.get('Degree') == 'Cmp': v.append('Cmp')
    return '.'.join(v)

L, LIX, A, AIX = [], {}, [], {}
def lex(lemma, pos, feats):
    key = (lemma, pos)
    if key not in LIX:
        gend = ''; asp = ''; anim = ''
        if pos in ('NOUN', 'PROPN'):
            ps = [p for p in morph.parse(lemma) if p.tag.POS == 'NOUN'] or morph.parse(lemma)
            t = ps[0].tag
            gend = 'pl' if 'Pltm' in t else {'masc': 'm', 'femn': 'f', 'neut': 'n', 'ms-f': 'mf'}.get(t.gender, '')
            if not gend: gend = {'Masc': 'm', 'Fem': 'f', 'Neut': 'n'}.get(feats.get('Gender'), '')
            anim = feats.get('Animacy', '')
        if pos in ('VERB', 'AUX'):
            asp = {'Perf': 'perf', 'Imp': 'impf'}.get(feats.get('Aspect'), '')
        gend = {'часы': 'pl', 'очки': 'pl', 'каникулы': 'pl'}.get(lemma, gend)
        LIX[key] = len(L); L.append([lemma, pos, gend, '', asp, anim])
    li = LIX[key]
    if pos in ('VERB', 'AUX') and not L[li][4]:
        L[li][4] = {'Perf': 'perf', 'Imp': 'impf'}.get(feats.get('Aspect'), '')
    return li
def ana(li, code):
    k = (li, code)
    if k not in AIX: AIX[k] = len(A); A.append([li, code])
    return AIX[k]

def fallback(word):
    p = morph.parse(word)[0]
    pos = {'NOUN': 'NOUN', 'ADJF': 'ADJ', 'ADJS': 'ADJ', 'VERB': 'VERB', 'INFN': 'VERB', 'PRTF': 'VERB', 'NPRO': 'PRON', 'PREP': 'ADP', 'CONJ': 'CCONJ', 'ADVB': 'ADV', 'PRCL': 'PART', 'NUMR': 'NUM'}.get(p.tag.POS, 'X')
    return p.normal_form, pos, {}


UD2PM = {'NOUN': {'NOUN'}, 'PROPN': {'NOUN'}, 'ADJ': {'ADJF', 'ADJS', 'COMP'}, 'VERB': {'VERB', 'INFN', 'PRTF', 'PRTS', 'GRND'},
         'AUX': {'VERB', 'INFN'}, 'ADV': {'ADVB', 'COMP', 'PRED'}, 'PRON': {'NPRO', 'ADJF'}, 'DET': {'ADJF', 'NPRO'},
         'NUM': {'NUMR', 'ADJF'}, 'ADP': {'PREP'}, 'CCONJ': {'CONJ'}, 'SCONJ': {'CONJ'}, 'PART': {'PRCL'}, 'INTJ': {'INTJ'}}
PMCASE = {'nomn': 'Nom', 'gent': 'Gen', 'gen2': 'Gen', 'datv': 'Dat', 'accs': 'Acc', 'ablt': 'Ins', 'loct': 'Loc', 'loc2': 'Loc', 'voct': 'Voc'}
def pm2ud(p):
    t = p.tag; f = {}
    if t.case: f['Case'] = PMCASE.get(t.case, '')
    if t.gender: f['Gender'] = {'masc': 'Masc', 'femn': 'Fem', 'neut': 'Neut'}.get(t.gender, '')
    if t.number: f['Number'] = {'sing': 'Sing', 'plur': 'Plur'}[t.number]
    if t.tense: f['Tense'] = {'past': 'Past', 'pres': 'Pres', 'futr': 'Fut'}[t.tense]
    if t.person: f['Person'] = t.person[0]
    if t.aspect: f['Aspect'] = {'perf': 'Perf', 'impf': 'Imp'}[t.aspect]
    if t.animacy: f['Animacy'] = {'anim': 'Anim', 'inan': 'Inan'}[t.animacy]
    pos = {'NOUN': 'NOUN', 'ADJF': 'ADJ', 'ADJS': 'ADJ', 'COMP': 'ADJ', 'VERB': 'VERB', 'INFN': 'VERB', 'PRTF': 'VERB', 'PRTS': 'VERB',
           'GRND': 'VERB', 'NPRO': 'PRON', 'PREP': 'ADP', 'CONJ': 'CCONJ', 'PRCL': 'PART', 'ADVB': 'ADV', 'PRED': 'ADV', 'NUMR': 'NUM', 'INTJ': 'INTJ'}.get(t.POS, 'X')
    if t.POS == 'INFN': f['VerbForm'] = 'Inf'
    if t.POS == 'ADJS': f['Variant'] = 'Short'
    if t.POS == 'COMP': f['Degree'] = 'Cmp'
    if t.POS == 'NOUN' and ({'Name', 'Surn', 'Geox', 'Orgn'} & set(t.grammemes)): pos = 'PROPN'
    return p.normal_form, pos, {k: v for k, v in f.items() if v}

FORM_FIX = {
 'живите': ('жить', 'VERB', {'Mood': 'Imp', 'Number': 'Plur', 'Aspect': 'Imp'}),
 'жите': ('жите', 'X', {}),
 'часы': ('часы', 'NOUN', None),
 'сел': ('сесть', 'VERB', {'Tense': 'Past', 'Gender': 'Masc', 'Number': 'Sing', 'Aspect': 'Perf'}),
 'села': ('сесть', 'VERB', {'Tense': 'Past', 'Gender': 'Fem', 'Number': 'Sing', 'Aspect': 'Perf'}),
 'сели': ('сесть', 'VERB', {'Tense': 'Past', 'Number': 'Plur', 'Aspect': 'Perf'}),
 'полку': ('полка', 'NOUN', {'Case': 'Acc', 'Number': 'Sing', 'Gender': 'Fem', 'Animacy': 'Inan'}),
 'воскресенье': ('воскресенье', 'NOUN', {'Case': 'Acc', 'Number': 'Sing', 'Gender': 'Neut', 'Animacy': 'Inan'}),
}
PROPN_FIX = {'Марсел': ('Марсель', 'PROPN'), 'Голл': ('Голль', 'PROPN'), 'Голля': ('Голль', 'PROPN'), 'Женевьев': ('Женевьева', 'PROPN'),
 'Симон': ('Симона', 'PROPN'), 'Симоне': ('Симона', 'PROPN'), 'Бовуаре': ('Бовуар', 'PROPN'), 'Вард': ('Варда', 'PROPN'), 'Ромь': ('Роми', 'PROPN'),
 'Живерня': ('Живерни', 'PROPN'), 'Рон': ('Рона', 'PROPN'), 'Анне': ('Анна', 'PROPN'), 'Ахматов': ('Ахматова', 'PROPN'), 'Андреев': ('Андрей', 'PROPN'),
 'Лозаннской': ('лозаннский', 'ADJ'), 'Алиса': ('Алис', 'PROPN'), 'Ла-рошель': ('Ла-Рошель', 'PROPN'), 'Ля-рошель': ('Ля-Рошель', 'PROPN')}
LEMMA_FIX = {'родный': 'родной', 'деньга': 'деньги', 'лыжа': 'лыжи', 'носка': 'носки', 'несчастие': 'несчастье', 'счастие': 'счастье', 'печение': 'печенье', 'воскресение': 'воскресенье', 'сапог': 'сапоги', 'туфля': 'туфли'}
LETTERS = set('абвгдеёжзийклмнопрстуфхцчшщъыьэюя')
def check(word, lemma, pos, feats, bt, start):
    lw = word.lower()
    if start > 0 and bt[start - 1] == '-' and (start < 2 or not bt[start - 2].isalpha()) and len(word) <= 4:
        return '-' + lw, 'SUF', {}
    if len(lw) == 1 and lw in LETTERS and lw not in 'авикосуя':
        return lw, 'LET', {}
    if norm(lw) in FORM_FIX:
        fl, fp, ff = FORM_FIX[norm(lw)]
        if ff is None: ff = {k: v for k, v in feats.items() if k in ('Case', 'Number')}; ff['Number'] = 'Plur'
        return fl, fp, ff
    if lw in ('в', 'на', 'о', 'к', 'с', 'у') and pos not in ('ADP',):
        return lw, 'ADP', {}
    ps = morph.parse(word)
    if not any(p.is_known for p in ps):
        if word[:1].isupper():
            return lemma if pos == 'PROPN' else word, 'PROPN', feats if pos == 'PROPN' else {}
        return lw, 'X', {}
    if pos == 'PROPN':
        if not any({'Name', 'Surn', 'Geox', 'Orgn', 'Patr'} & set(p.tag.grammemes) for p in ps):
            cands = [p for p in ps if p.tag.POS in ('NOUN', 'ADJF', 'CONJ')]
            if cands:
                return pm2ud(next((p for p in cands if PMCASE.get(p.tag.case) == feats.get('Case')), cands[0]))
    okpos = UD2PM.get(pos, set())
    cands = [p for p in ps if p.tag.POS in okpos]
    if pos == 'PROPN' and cands:
        return lemma, pos, feats
    if not cands:
        cands = ps
        want = feats.get('Case')
        best = next((p for p in cands if PMCASE.get(p.tag.case) == want), cands[0]) if want else cands[0]
        return pm2ud(best)
    if norm(lemma) not in {norm(p.normal_form) for p in cands}:
        want = feats.get('Case')
        best = next((p for p in cands if PMCASE.get(p.tag.case) == want), cands[0]) if want else cands[0]
        return best.normal_form, pos, feats
    return lemma, pos, feats

OVERRIDE_LEMMA = {('свой', 'DET'): 'свой'}
C, F, FS = {}, {}, {}
RUN = re.compile(r"[А-Яа-яЁё]+(?:-[А-Яа-яЁё]+)*(?:[^A-Za-zÀ-ÿ]*?[А-Яа-яЁё]+(?:-[А-Яа-яЁё]+)*)*")
for bt in sorted(blocks):
    words = list(WRE.finditer(bt))
    key = ' '.join(m.group() for m in words)
    res = {}
    for run in RUN.finditer(bt):
        rt = list(run.group())
        for mm in WRE.finditer(run.group()):
            before = run.group()[:mm.start()].rstrip()
            if mm.group()[:1].isupper() and (not before or before[-1] in '.?!—–:'):
                ps0 = morph.parse(mm.group())
                if not any({'Name', 'Surn', 'Geox', 'Orgn', 'Patr'} & set(p.tag.grammemes) for p in ps0[:2]):
                    rt[mm.start()] = rt[mm.start()].lower()
        doc = Doc(''.join(rt)); doc.segment(seg); doc.tag_morph(mt)
        for t in doc.tokens:
            t.lemmatize(mv)
            res[run.start() + t.start] = t
    ids = []
    for m in words:
        t = res.get(m.start())
        if t is not None and norm(t.text) == norm(m.group()):
            pos = t.pos if t.pos != 'X' else fallback(m.group())[1]
            lemma = t.lemma if t.pos != 'X' else fallback(m.group())[0]
            feats = t.feats or {}
        else:
            lemma, pos, feats = fallback(m.group())
        lemma, pos, feats = check(m.group(), lemma, pos, feats, bt, m.start())
        lemma = norm(lemma) if pos not in ('PROPN', 'SUF', 'LET', 'X') else (lemma[:1].upper() + lemma[1:] if pos == 'PROPN' else lemma)
        lemma = lemma.replace('е', 'е')
        lemma = LEMMA_FIX.get(lemma, lemma)
        lw0 = norm(m.group())
        nxt = norm(words[words.index(m) + 1].group()) if words.index(m) + 1 < len(words) else ''
        if lw0 == 'вилки' and nxt == 'и': feats = {'Case': 'Nom', 'Number': 'Plur', 'Gender': 'Fem'}
        if pos in ('ADJ', 'DET') and re.search(r'(ом|ем)$', lw0) and not re.search(r'(ого|ему|ом у)$', lw0):
            feats = dict(feats); feats['Case'] = 'Loc'; feats['Number'] = 'Sing'
            if feats.get('Gender') not in ('Masc', 'Neut'): feats['Gender'] = 'Masc'
        if lw0 in ('году', 'веке') and pos == 'NOUN':
            feats = dict(feats); feats['Case'] = 'Loc'; feats['Number'] = 'Sing'; feats['Gender'] = 'Masc'
        if pos == 'PROPN' and lemma in PROPN_FIX: lemma, pos = PROPN_FIX[lemma]
        if pos == 'PROPN' and lemma == 'А': lemma, pos, feats = 'а', 'CCONJ', {}
        li = lex(lemma, pos, feats)
        ai = ana(li, feats_code(pos, feats))
        ids.append(ai)
        nf = norm(m.group())
        F.setdefault(nf, [])
        if ai not in F[nf]: F[nf].append(ai)
        if m.group().lower() != nf: FS[nf] = m.group().lower()
    # accord : adjectif ou déterminant devant un nom -> même cas que le nom
    for x in range(len(words) - 1):
        ax, ay = A[ids[x]], A[ids[x + 1]]
        if L[ax[0]][1] in ('ADJ', 'DET') and L[ay[0]][1] in ('NOUN', 'PROPN') and bt[words[x].end():words[x + 1].start()].strip() == '':
            cx = next((v for v in ax[1].split('.') if v in ('Nom', 'Gen', 'Dat', 'Acc', 'Ins', 'Loc')), None)
            cy = next((v for v in ay[1].split('.') if v in ('Nom', 'Gen', 'Dat', 'Acc', 'Ins', 'Loc')), None)
            if cx and cy and cx != cy:
                inv = {v: k for k, v in PMCASE.items() if k not in ('gen2', 'loc2')}
                if any(PMCASE.get(p.tag.case) == cy for p in morph.parse(words[x].group())):
                    ids[x] = ana(ax[0], ax[1].replace(cx, cy))
    # dans un nombre ordinal composé, seuls les derniers mots se déclinent
    for x in range(len(words) - 1):
        a0 = A[ids[x]]; lm = L[a0[0]]
        if lm[1] in ('NUM',) or lm[0] in ('тысяча', 'миллион', 'сто', 'девятьсот', 'восемьсот', 'семьсот', 'шестьсот', 'пятьсот', 'полмиллиона'):
            y = x + 1
            while y < len(words) and (L[A[ids[y]][0]][1] == 'NUM' or L[A[ids[y]][0]][0] in ('тысяча', 'сто', 'девятьсот', 'восемьсот', 'семьсот', 'шестьсот', 'пятьсот')):
                y += 1
            if y < len(words) and L[A[ids[y]][0]][1] == 'ADJ' and re.search(r'(ом|ем|ый|ой|ий)$', norm(words[y].group())) and norm(words[y].group()) not in ('большой',):
                ids[x] = ana(a0[0], 'Frz')
    if key not in C: C[key] = ids

# ---------- mots en plus : liste de vocabulaire, mots des générateurs, et toutes leurs formes ----------
extra_words = []
vpath = HERE / 'voc_lemmas.json'
if vpath.exists():
    extra_words += [w for w in json.loads(vpath.read_text()) if len(w) > 1 or w in ('я', 'а', 'и', 'в', 'к', 'о', 'с', 'у')]
VFIX = {'возвраща': 'возвращаться', 'вози': 'возить', 'встава': 'вставать', 'иностра': 'иностранец', 'опа': 'опаздывать', 'познаком': 'познакомиться',
        'посыла': 'посылать', 'приходи': 'приходить', 'сове': 'советовать', 'убива': 'убивать', 'уезжа': 'уезжать', 'устава': 'уставать', 'шути': 'шутить'}
extra_words = [VFIX.get(w, w) for w in extra_words if w not in ('В', 'И', 'К', 'О', 'С', 'У', 'Всего', 'Спокойной', 'Пока', 'До')]
extra_words += re.findall(r'"w":"([^"]+)"', (SITE / 'gen.js').read_text())
txt = (SITE / 'index.html').read_text()
a = txt.find("/* ---------- générateurs d'exercices des fiches"); txt = txt[a:txt.find('/* ---------- navigation par ancre', a)]
extra_words += [m.group() for m in re.finditer(r'(?<![-/А-Яа-яЁё])[а-яё]{3,}(?:-[а-яё]+)*(?![А-Яа-яЁё])', txt)]
BADW = {'восьму', 'взяму', 'взямёшь', 'бер', 'сель', 'положим', 'ого', 'синь', 'полый', 'парка', 'парковый', 'леса', 'старое', 'главное', 'целое'}
def code_of(p):
    lem, pos, f = pm2ud(p)
    return lem, pos, f
done_lex = set()
def add_paradigm(li):
    lemma, pos = L[li][0], L[li][1]
    if pos not in ('NOUN', 'PROPN', 'ADJ', 'VERB', 'AUX', 'PRON', 'DET', 'NUM') or li in done_lex: return
    done_lex.add(li)
    want = UD2PM.get(pos, set())
    ps = [p for p in morph.parse(lemma) if norm(p.normal_form) == norm(lemma) and p.tag.POS in want] or [p for p in morph.parse(lemma) if p.tag.POS in want][:1]
    if not ps: return
    for fp in ps[0].lexeme:
        if fp.tag.POS in ('PRTF', 'PRTS', 'GRND'): continue
        _, _, f = pm2ud(fp)
        if pos in ('VERB', 'AUX') and L[li][4]: f['Aspect'] = {'perf': 'Perf', 'impf': 'Imp'}[L[li][4]]
        ai = ana(li, feats_code(pos, f))
        nf = norm(fp.word)
        F.setdefault(nf, [])
        if ai not in F[nf]: F[nf].append(ai)
        if fp.word != nf: FS[nf] = fp.word
for w in dict.fromkeys(extra_words):
    if norm(w) in BADW or ' ' in w: continue
    ps = morph.parse(w)
    if not any(p.is_known for p in ps): continue
    if not w[:1].isupper():
        ps = [p for p in ps if not ({'Name', 'Surn', 'Geox', 'Orgn', 'Patr'} & set(p.tag.grammemes))] or ps
    p = ps[0]
    lemma, pos, f = pm2ud(p)
    if pos == 'X': continue
    lemma = norm(lemma) if pos != 'PROPN' else lemma[:1].upper() + lemma[1:]
    lemma = LEMMA_FIX.get(lemma, lemma)
    if pos == 'PROPN' and not w[:1].isupper(): pos = 'NOUN'
    if w[:1].isupper() and pos == 'NOUN': lemma, pos = PROPN_FIX.get(w, (w, 'PROPN'))
    if (lemma, pos) not in LIX and pos in ('VERB', 'AUX') and p.tag.aspect: f['Aspect'] = {'perf': 'Perf', 'impf': 'Imp'}[p.tag.aspect]
    li = lex(lemma, pos, f)
    ai = ana(li, feats_code(pos, f))
    nf = norm(w)
    F.setdefault(nf, [])
    if ai not in F[nf]: F[nf].append(ai)
for li in range(len(L)):
    add_paradigm(li)

# ---------- traductions ----------
gpath = HERE / 'glosses.json'
GJ = json.loads(gpath.read_text()) if gpath.exists() else {'G': {}, 'PGEN': {}, 'YO': []}
G, PGEN, YO = GJ['G'], GJ['PGEN'], {norm(w): w for w in GJ['YO']}
DEFAULT = {'SUF': 'terminaison (tableau de grammaire)', 'LET': 'lettre de l\'alphabet', 'X': 'forme incorrecte (piège du QCM ou faute corrigée)'}
missing = []
for row in L:
    g = G.get(row[0] + '|' + row[1])
    if g is None and row[1] != 'PROPN': g = G.get(row[0])
    if g is None: g = DEFAULT.get(row[1])
    if g: row[3] = g
    else: missing.append(row[0] + '|' + row[1])
    if row[1] == 'PROPN' and row[0] in PGEN: row[2] = PGEN[row[0]]
    if row[0] in YO: row[0] = YO[row[0]]
(HERE / 'missing.txt').write_text('\n'.join(missing))

# ---------- vocabulaire des thèmes ----------
V, seen = [], set()
for t in DATA['T']:
    for q in t['q']:
        for txt in (q[0], q[2]):
            key = ' '.join(m.group() for m in WRE.finditer(txt))
            for ai in C.get(key, []):
                li = A[ai][0]
                if L[li][1] in ('NOUN', 'VERB', 'ADJ') and li not in seen and L[li][3]:
                    seen.add(li); V.append(li)

out = {'L': L, 'A': A, 'C': C, 'F': F, 'FS': FS, 'V': V}
(SITE / 'dico.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')))
print(len(L), 'lemmes,', len(A), 'analyses,', len(C), 'contextes,', len(V), 'mots de vocabulaire,', len(missing), 'traductions manquantes')
print('taille', (SITE / 'dico.json').stat().st_size // 1024, 'Ko')
