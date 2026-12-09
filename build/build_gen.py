"""Tables de déclinaison pour les générateurs d'exercices -> SITE/gen.js
Usage : python3 build_gen.py SITE_DIR
Cas dans l'ordre : nominatif, génitif, datif, accusatif, instrumental, prépositionnel."""
import inspect, json, sys
from pathlib import Path
if not hasattr(inspect, 'getargspec'):
    inspect.getargspec = lambda f: inspect.getfullargspec(f)[:4]
import pymorphy2

m = pymorphy2.MorphAnalyzer()
C = ['nomn', 'gent', 'datv', 'accs', 'ablt', 'loct']

def noun_parse(w):
    lw = w.lower()
    ps = [p for p in m.parse(lw) if p.tag.POS == 'NOUN' and p.normal_form.replace('ё', 'е') == lw.replace('ё', 'е')]
    return ps[0]

def cap(w, like):
    return w[:1].upper() + w[1:] if like[:1].isupper() else w

def noun(w, fr, **kw):
    p = noun_parse(w)
    sg = [cap(p.inflect({c, 'sing'}).word, w) for c in C]
    pl = None
    if 'Sgtm' not in p.tag and not kw.get('nopl'):
        pi = [p.inflect({c, 'plur'}) for c in C]
        if all(pi): pl = [cap(x.word, w) for x in pi]
    d = {'w': w, 'fr': fr, 'g': {'masc': 'm', 'femn': 'f', 'neut': 'n'}.get(p.tag.gender, 'm'),
         'an': 1 if p.tag.animacy == 'anim' else 0, 'sg': sg, 'pl': pl}
    d.update({k: v for k, v in kw.items() if k != 'nopl'})
    return d

def adj(w, fr):
    p = [x for x in m.parse(w) if x.tag.POS == 'ADJF'][0]
    f = lambda *g: p.inflect(set(g)).word
    return {'w': w, 'fr': fr,
            'm': [f(c, 'masc') if c != 'accs' else f('accs', 'masc', 'inan') for c in C],
            'ma': f('accs', 'masc', 'anim'),
            'f': [f(c, 'femn') for c in C],
            'n': [f(c, 'neut') for c in C],
            'pl': [f(c, 'plur') if c != 'accs' else f('accs', 'plur', 'inan') for c in C],
            'pla': f('accs', 'plur', 'anim')}

L2 = 'Exception : prépositionnel de lieu en -у accentué'
IND = 'Exception : nom indéclinable, il ne change jamais'
VO = 'Exception : во au lieu de в devant в / ф + consonne'
PLACES = [
    noun('музей', 'musée', p='в'), noun('театр', 'théâtre', p='в'), noun('университет', 'université', p='в'),
    noun('библиотека', 'bibliothèque', p='в'), noun('школа', 'école', p='в'), noun('парк', 'parc', p='в'),
    noun('город', 'ville', p='в'), noun('деревня', 'village', p='в'), noun('магазин', 'magasin', p='в'),
    noun('ресторан', 'restaurant', p='в'), noun('класс', 'classe', p='в'), noun('аудитория', 'salle de cours', p='в', r='-ия → -ии'),
    noun('лаборатория', 'laboratoire', p='в', r='-ия → -ии'), noun('больница', 'hôpital', p='в'), noun('квартира', 'appartement', p='в'),
    noun('комната', 'chambre', p='в'), noun('общежитие', 'résidence étudiante', p='в', r='-ие → -ии'), noun('бассейн', 'piscine', p='в'),
    noun('здание', 'bâtiment', p='в', r='-ие → -ии'), noun('банк', 'banque', p='в'),
    noun('кафе', 'café', p='в', x=IND, nopl=1), noun('кино', 'cinéma', p='в', x=IND, nopl=1, noadj=1),
    noun('сад', 'jardin', p='в', l2='саду', x=L2), noun('лес', 'forêt', p='в', l2='лесу', x=L2),
    noun('шкаф', 'armoire', p='в', l2='шкафу', x=L2), noun('аэропорт', 'aéroport', p='в', l2='аэропорту', x=L2),
    noun('выставка', 'exposition', p='на'), noun('концерт', 'concert', p='на'), noun('лекция', 'cours magistral', p='на', r='-ия → -ии'),
    noun('урок', 'leçon', p='на'), noun('занятие', 'cours', p='на', r='-ие → -ии'), noun('работа', 'travail', p='на', nopl=1),
    noun('улица', 'rue', p='на'), noun('площадь', 'place', p='на', r='féminin en -ь → -и'), noun('вокзал', 'gare', p='на'),
    noun('почта', 'poste', p='на', nopl=1, noadj=1), noun('стадион', 'stade', p='на'), noun('рынок', 'marché', p='на'),
    noun('остановка', 'arrêt', p='на'), noun('факультет', 'faculté', p='на'), noun('этаж', 'étage', p='на'),
    noun('море', 'mer', p='на'), noun('юг', 'sud', p='на', nopl=1, noadj=1), noun('север', 'nord', p='на', nopl=1, noadj=1),
    noun('балет', 'ballet', p='на'), noun('экскурсия', 'excursion', p='на', r='-ия → -ии'), noun('кухня', 'cuisine', p='на'),
    noun('пол', 'sol', p='на', l2='полу', x=L2, nopl=1), noun('мост', 'pont', p='на', l2='мосту', x=L2),
    noun('берег', 'rive', p='на', l2='берегу', x=L2),
]
CITIES = [noun(w, fr, p='в', city=1, nopl=1, **kw) for w, fr, kw in [
    ('Москва', 'Moscou', {}), ('Париж', 'Paris', {}), ('Лион', 'Lyon', {}), ('Марсель', 'Marseille', {}), ('Женева', 'Genève', {}),
    ('Россия', 'Russie', {'r': '-ия → -ии'}), ('Италия', 'Italie', {'r': '-ия → -ии'}), ('Испания', 'Espagne', {'r': '-ия → -ии'}),
    ('Германия', 'Allemagne', {'r': '-ия → -ии'}), ('Япония', 'Japon', {'r': '-ия → -ии'}), ('Нормандия', 'Normandie', {'r': '-ия → -ии'}),
    ('Англия', 'Angleterre', {'r': '-ия → -ии'}), ('Китай', 'Chine', {}), ('Берлин', 'Berlin', {}), ('Рим', 'Rome', {}),
    ('Франция', 'France', {'r': '-ия → -ии', 'vo': 1, 'x': VO})]]
FLEET = 'Exception : la voyelle du radical disparaît'
PEOPLE = [
    noun('брат', 'frère', xpl='Exception : pluriel братья, accusatif pluriel братьев'),
    noun('друг', 'ami', xpl='Exception : pluriel друзья, accusatif pluriel друзей'),
    noun('студент', 'étudiant'), noun('преподаватель', 'enseignant'), noun('сосед', 'voisin', xpl='Exception : pluriel соседи, accusatif pluriel соседей'),
    noun('отец', 'père', x=FLEET + ' : отец → отца'), noun('сын', 'fils', xpl='Exception : pluriel сыновья, accusatif pluriel сыновей'),
    noun('дедушка', 'grand-père', x='Exception : masculin en -а, il se décline comme un nom féminin (дедушку)', nopl=1),
    noun('папа', 'papa', x='Exception : masculin en -а, il se décline comme un nom féminin (папу)', nopl=1),
    noun('мальчик', 'garçon'), noun('ребёнок', 'enfant', xpl='Exception : pluriel дети, accusatif pluriel детей'),
    noun('мама', 'maman', nopl=1), noun('сестра', 'sœur', xpl='Exception : accusatif pluriel сестёр'), noun('подруга', 'amie', xpl='Exception : accusatif pluriel подруг (sans terminaison)'),
    noun('бабушка', 'grand-mère', nopl=1), noun('студентка', 'étudiante', xpl='Exception : accusatif pluriel студенток'),
    noun('мать', 'mère', x='Exception : мать ne change pas à l\'accusatif, mais матери aux autres cas', nopl=1),
    noun('дочь', 'fille', x='Exception : дочь ne change pas à l\'accusatif, mais дочери aux autres cas', nopl=1),
    noun('собака', 'chien'), noun('кошка', 'chat', xpl='Exception : accusatif pluriel кошек'),
    noun('Андрей', 'André', nopl=1), noun('Игорь', 'Igor', nopl=1), noun('Иван', 'Ivan', nopl=1),
    noun('Катя', 'Katia', nopl=1), noun('Анна', 'Anna', nopl=1), noun('Мария', 'Marie', nopl=1),
]
# pluriels irréguliers corrigés à la main si l'analyseur se trompe
for d in PEOPLE:
    if d['w'] == 'ребёнок': d['pl'] = ['дети', 'детей', 'детям', 'детей', 'детьми', 'детях']
THINGS = [
    noun('книга', 'livre', v=['читаю', 'покупаю', 'ищу']), noun('журнал', 'magazine', v=['читаю', 'покупаю']),
    noun('газета', 'journal', v=['читаю', 'покупаю']), noun('письмо', 'lettre', v=['читаю', 'пишу']),
    noun('статья', 'article', v=['читаю', 'пишу']), noun('фильм', 'film', v=['смотрю']), noun('балет', 'ballet', v=['смотрю']),
    noun('музыка', 'musique', v=['слушаю', 'люблю'], nopl=1), noun('машина', 'voiture', v=['покупаю', 'ищу']),
    noun('словарь', 'dictionnaire', v=['покупаю', 'ищу']), noun('тетрадь', 'cahier', v=['покупаю', 'ищу'], r='féminin en -ь : ne change pas'),
    noun('сумка', 'sac', v=['покупаю', 'ищу']), noun('ручка', 'stylo', v=['покупаю', 'ищу']), noun('картина', 'tableau', v=['покупаю', 'люблю']),
    noun('вещь', 'chose', v=['покупаю', 'ищу'], r='féminin en -ь : ne change pas'), noun('город', 'ville', v=['люблю']),
    noun('кофе', 'café', v=['пью', 'покупаю', 'люблю'], x='Exception : кофе est masculin et indéclinable', nopl=1),
    noun('задание', 'exercice', v=['делаю', 'пишу']), noun('слово', 'mot', v=['учу', 'пишу']),
]
ADJS = [adj(w, fr) for w, fr in [
    ('новый', 'nouveau'), ('старый', 'vieux'), ('большой', 'grand'), ('маленький', 'petit'), ('красивый', 'beau'),
    ('хороший', 'bon'), ('русский', 'russe'), ('интересный', 'intéressant'), ('главный', 'principal'), ('известный', 'célèbre'),
    ('французский', 'français'), ('синий', 'bleu'), ('младший', 'cadet'), ('старший', 'aîné'), ('последний', 'dernier')]]
PLACE_ADJ = ['новый', 'старый', 'большой', 'маленький', 'красивый', 'хороший', 'интересный', 'главный', 'известный']
PERSON_ADJ = ['новый', 'старый', 'младший', 'старший', 'хороший', 'русский', 'французский', 'маленький']
THING_ADJ = ['новый', 'старый', 'интересный', 'русский', 'французский', 'синий', 'большой', 'хороший', 'красивый', 'последний']
ADJX = {'большой': 'Attention : accent sur la terminaison, donc -ой / -ом (в большой, о большом)',
        'хороший': 'Attention : после ш non accentué → -ей / -ем (в хорошей, о хорошем)',
        'синий': 'Attention : adjectif mou → -ей / -ем / -юю (синей, синем, синюю)',
        'последний': 'Attention : adjectif mou → -ей / -ем / -юю',
        'младший': 'Attention : après ш non accentué → -ей / -ем, mais -его à l\'accusatif animé',
        'старший': 'Attention : après ш non accentué → -ей / -ем, mais -его à l\'accusatif animé'}
for d in PLACES:
    if d['w'] == 'пол': d['sg'][3] = 'пол'
for d in CITIES:
    if d['g'] == 'm': d['sg'][3] = d['sg'][0]
out = {'PLACES': PLACES, 'CITIES': CITIES, 'PEOPLE': PEOPLE, 'THINGS': THINGS, 'ADJS': {a['w']: a for a in ADJS},
       'PLACE_ADJ': PLACE_ADJ, 'PERSON_ADJ': PERSON_ADJ, 'THING_ADJ': THING_ADJ, 'ADJX': ADJX}
site = Path(sys.argv[1])
(site / 'gen.js').write_text('window.RKI_GEN=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
for group in ('PLACES', 'CITIES', 'PEOPLE', 'THINGS'):
    for d in out[group]:
        print(group[0], d['w'], d['sg'][3], d['sg'][5], (d['pl'] or ['-'] * 6)[3], (d['pl'] or ['-'] * 6)[5], d.get('l2', ''))
for a in ADJS: print('A', a['w'], a['m'][5], a['f'][5], a['f'][3], a['ma'], a['pla'], a['pl'][5])
