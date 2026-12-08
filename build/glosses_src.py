"""Traductions françaises du dictionnaire. Clé : lemme, ou lemme|catégorie quand il faut distinguer."""
import json
from pathlib import Path

G = {}
def add(block):
    for line in block.strip().splitlines():
        k, v = line.split('=', 1)
        G[k.strip()] = v.strip()

add("""
а|CCONJ = et, mais (opposition)
что|SCONJ = que (conjonction)
что|PRON = quoi, que, ce que
что = quoi, que
не = ne… pas
я = je, moi
никто = personne (никто не… = personne ne…)
видеть = voir (perf. увидеть)
ничто = rien (ничего не… = ne… rien)
знать = savoir, connaître
и|CCONJ = et
и|PART = aussi, même
и = et
студент = étudiant
учитель = professeur, enseignant
отец = père
ребенок = enfant (pl. дети)
мама = maman
книга = livre
мать = mère
дочь = fille (de quelqu'un)
тетрадь = cahier
русский = russe
музыка = musique
синий = bleu (foncé)
машина = voiture
в = dans, à, en (+ prép. : où ; + acc. : vers où, quand)
какой = quel, quelle
город = ville
вы = vous
родиться = naître
жить = vivre, habiter
сейчас = maintenant
сколько = combien
вставать = se lever (perf. встать)
ложиться = se coucher (perf. лечь)
спать = dormir
час = heure
день = jour, journée
обычно = d'habitude
где = où (sans mouvement)
учиться = faire ses études, étudier (quelque part)
на = sur, à (+ prép. : où ; + acc. : vers où, pour combien de temps)
факультет = faculté
к = vers, chez (+ datif)
языковой = de langue, linguistique
группа = groupe
относиться = appartenir, se rapporter (к + datif)
язык = langue
другой = autre
этот = ce, cet, cette
у = chez, près de (+ gén.) ; у меня есть = j'ai
быть = être
домашний = de la maison, domestique (домашнее задание = devoirs)
питомец = animal de compagnie
кто = qui
это|PRON = ceci, c'est
это|DET = ce, cet, cette
это = ce, c'est
как|ADV = comment
как|SCONJ = comme
как = comment, comme
он = il, lui
звать = appeler (Как тебя зовут ? = Comment t'appelles-tu ?)
автор = auteur
который = qui, lequel (relatif)
писать = écrire (perf. написать)
или = ou
время = temps (neutre, gén. времени)
ваш = votre, vos
любимый = préféré
почему = pourquoi
взгляд = regard ; на мой взгляд = à mon avis
уметь = savoir (faire)
делать = faire (perf. сделать)
хороший|ADV = mieux (лучше, comparatif de хорошо)
хороший = bon, bien
чем = que (dans une comparaison)
рассказать = raconter (imperf. рассказывать)
смешной = drôle
история = histoire
о = de, sur, au sujet de (+ prép.) ; об devant une voyelle
свой = son propre, sa propre (possessif réfléchi)
есть|VERB = il y a ; у меня есть = j'ai ; manger
тысяча = mille
девятьсот = neuf cents
пятнадцатый = quinzième
год = année, an
пятнадцать = quinze
пятидесятый = cinquantième
любить = aimer
родной = natal ; родной язык = langue maternelle
курс = année d'études ; cours
занятие = cours, séance
бывать = avoir lieu (d'habitude), se trouver
слово = mot
детство = enfance
обедать = déjeuner (perf. пообедать)
находиться = se trouver
цвет = couleur
буква = lettre (de l'alphabet)
алфавит = alphabet
создать = créer
изучать = étudier (une matière)
иностранный = étranger
учить = apprendre (quelque chose) ; enseigner
они = ils, elles
выбрать = choisir
когда = quand
основать = fonder
человек = personne, être humain (pl. люди)
говорить = parler, dire (perf. сказать)
хорошо = bien
завтракать = prendre le petit-déjeuner
ужинать = dîner
страна = pays
называться = s'appeler (pour une chose)
главный = principal
улица = rue ; на улице = dehors
дисциплина = matière, discipline
нравиться = plaire ; мне нравится = j'aime
большой|ADV = plus (больше)
большой = grand
весь = tout, toute, tous (весь день = toute la journée)
с = avec (+ instr.)
готовить = préparer, cuisiner (perf. приготовить)
задание = devoir, exercice
гулять = se promener
куда = où (vers où)
маленький = petit
трудный = difficile
легкий = facile ; léger
тема = thème, sujet
самый = le plus (самый трудный = le plus difficile)
по = selon, sur ; по вечерам = le soir
вечер = soir, soirée
хотеть = vouloir
продолжить = continuer
магистратура = master
докторантура = doctorat
начать = commencer (imperf. начинать)
выходной|NOUN = jour de congé ; на выходных = le week-end
выходной = de congé ; выходные = le week-end
работать = travailler
после = après (+ gén.)
университет = université
часто = souvent
баловаться = faire des bêtises
играть = jouer
каникулы = vacances (scolaires)
легко = facilement ; c'est facile
думать = penser
известный = célèbre, connu
исторический = historique ; исторический факультет = faculté d'histoire
событие = événement
произойти = se produire, avoir lieu
довольный = content, satisfait
что-то = quelque chose
изменить = changer
брат = frère
преподаватель = enseignant
сестра = sœur
друг = ami
сын = fils
сосед = voisin
родитель = parent (родители = les parents)
окно = fenêtre
письмо = lettre (courrier)
стол = table
журнал = magazine, revue
булочная = boulangerie
столовая = cantine
парикмахерская = salon de coiffure
кондитерский = de pâtisserie ; кондитерская = pâtisserie
больной = malade
рабочий|NOUN = ouvrier
рабочий = de travail ; ouvrier
мороженое = glace (dessert)
шампанское = champagne
читать = lire (perf. прочитать)
неделя = semaine
прочитать = lire en entier (imperf. читать)
за = en (за неделю = en une semaine) ; derrière ; à (сесть за стол)
суббота = samedi
два = deux
автобус = bus
поезд = train
метро = métro (indéclinable)
скрипка = violon
пианино = piano (indéclinable)
нигде = nulle part (нигде не)
дом = maison
смотреть = regarder (perf. посмотреть)
фильм = film
экран = écran
выучить = apprendre (jusqu'au bout) (imperf. учить)
строить = construire (perf. построить)
построить = construire (imperf. строить)
приготовить = préparer (imperf. готовить)
написать = écrire (imperf. писать)
сад = jardin (в саду)
лес = forêt (в лесу)
шкаф = armoire (в шкафу)
пол = sol, plancher (на полу)
мост = pont (на мосту)
угол = coin (в углу)
берег = rive, bord (на берегу)
аэропорт = aéroport (в аэропорту)
восемьсот = huit cents
девяносто = quatre-vingt-dix
пятый = cinquième
польский = polonais
чешский = tchèque
болгарский = bulgare
сербский = serbe
ездить = aller en transport (habitude, aller-retour)
поехать = partir, aller en transport (futur) (imperf. ехать)
потому = потому что = parce que
рыба = poisson
курица = poulet, poule
мясо = viande
сыр = fromage
каждый = chaque
собака = chien
кот = chat
семь = sept
восемь = huit
до = jusqu'à, avant (+ gén.) ; до нашей эры = av. J.-C.
наш = notre, nos
эра = ère
девятый = neuvième
век = siècle
прошлый = dernier, passé (в прошлом году = l'année dernière)
назад = il y a (неделю назад) ; en arrière
школа = école
лаборатория = laboratoire
музей = musée
больница = hôpital
библиотека = bibliothèque
биология = biologie
физика = physique
литература = littérature
лингвистика = linguistique
математика = mathématiques
их = leur, leurs ; les, eux (pronom)
вторник = mardi
старый = vieux, ancien
интересно = c'est intéressant
мяукать = miauler
лаять = aboyer
второй = deuxième
выставка = exposition
диван = canapé
север = nord
юг = sud
запад = ouest
восток = est
центр = centre
сесть = s'asseoir (imperf. садиться)
целый = entier (целый день = toute la journée)
пять = cinq
миллион = million
нет = non ; нет + gén. = il n'y a pas
она = elle
мало = peu
ходить = aller à pied (habitude, aller-retour)
кино = cinéma (indéclinable)
театр = théâtre
концерт = concert
черный = noir
белый = blanc
серый = gris
рыжий = roux
коричневый = marron, brun
повесить = accrocher, suspendre (imperf. вешать)
висеть = être accroché, pendre
телевизор = télévision (le poste)
через = dans (через час = dans une heure) ; à travers
поставить = poser debout, mettre (imperf. ставить)
стоять = être debout, être posé debout
месяц = mois
поле = champ
взять = prendre (imperf. брать)
пойти = aller, partir à pied (futur) (imperf. идти)
тепло|NOUN = chaleur
тепло = il fait chaud, il fait bon
жаркий = très chaud ; жарко = il fait très chaud
идти = aller à pied (en ce moment, dans une direction)
июнь = juin
садиться = s'asseoir (perf. сесть)
интернет = internet
страница = page
ты = tu, toi
давать = donner ; давай… = allons, faisons…
следующий = suivant, prochain
филологический = de philologie ; филологический факультет = faculté des lettres
лежать = être couché, être posé à plat
сидеть = être assis
ваза = vase
ящик = tiroir, caisse
двадцать = vingt
первый = premier
по-русски = en russe (говорить по-русски)
мой = mon, ma, mes
лето = été ; этим летом = cet été
ли = est-ce que (particule interrogative)
ковер = tapis
лечь = se coucher (imperf. ложиться)
ночь = nuit
рассказывать = raconter (perf. рассказать)
свитер = pull
голубой = bleu clair
мы = nous
урок = leçon, cours
утро = matin
пожалуйста = s'il vous plaît
медицинский = médical ; медицинский факультет = faculté de médecine
де = de (particule des noms français)
больший = plus grand ; больше = plus
аудитория = salle de cours
ботанический = botanique
почта = poste
начало = début
новый = nouveau
прошлое = passé
шестой = sixième
никогда = jamais (никогда не)
его = son, sa, ses (à lui) ; le, lui (pronom)
комната = chambre, pièce
семьдесят = soixante-dix
ждать = attendre
встречать = rencontrer, accueillir (perf. встретить)
слушать = écouter
покупать = acheter (perf. купить)
искать = chercher
вспоминать = se souvenir de
площадь = place
стадион = stade
рынок = marché
вокзал = gare
остановка = arrêt
море = mer
класс = classe
парк = parc
деревня = village, campagne
учеба = études
лекция = cours magistral
работа = travail
красный = rouge
юбка = jupe
убирать = ranger (perf. убрать)
положить = poser à plat, mettre (imperf. класть)
вещь = chose, affaire
место = place, endroit
четыре = quatre
бабушка = grand-mère
экономический = économique ; экономический факультет = faculté d'économie
брюссельский = de Bruxelles
интересный = intéressant
полезный = utile
мячик = petite balle
набережная = quai
золотой = d'or, doré
голова = tête
пробка = embouteillage ; bouchon
шум = bruit
снять = tourner (un film) ; enlever
кнель = quenelle
лионский = lyonnais
салат = salade
сладкий = sucré
пралине = praline (indéclinable)
примерно = environ
пятьсот = cinq cents
май = mai
общий = commun, général ; в общем = en général
но = mais
частый = fréquent ; чаще = plus souvent
заниматься = s'occuper de, faire (du sport), étudier
спорт = sport
пятница = vendredi
тридцать = trente
три = trois
десять = dix
гласный = voyelle (гласная)
один = un, seul
согласный = consonne (согласная)
знак = signe
твердый = dur ; твёрдый знак = signe dur (ъ)
мягкий = mou ; мягкий знак = signe mou (ь)
славянский = slave
азбука = alphabet, abécédaire
кириллица = cyrillique
потом = ensuite
ученик = élève, disciple
так = ainsi, comme ça, si
честь = honneur ; в честь = en l'honneur de
полмиллиона = un demi-million
использовать = utiliser
гораздо = beaucoup (+ comparatif)
балет = ballet
английский = anglais
испанский = espagnol
красивый = beau
культура = culture
нож = couteau
вилка = fourchette
стоить = coûter
камин = cheminée
стена = mur
во-первых = premièrement
во-вторых = deuxièmement
вчера = hier
бассейн = piscine
завтра = demain
подруга = amie
встретить = rencontrer (imperf. встречать)
спрашивать = demander, interroger (perf. спросить)
квартира = appartement
мочь = pouvoir
уже = déjà
да = oui
пообедать = déjeuner (perf. de обедать)
полчаса = une demi-heure
московский = de Moscou
санкт-петербургский = de Saint-Pétersbourg
высокий = haut ; высший = supérieur (Высшая нормальная школа = ENS)
нормальный = normal ; Высшая нормальная школа = ENS
приходить = venir, arriver (perf. прийти)
домой = à la maison (direction)
ручка = stylo
бумага = papier
сначала = d'abord
наука = science
кошка = chat (femelle), chatte
там = là-bas
семья = famille
очень = très
красиво = joliment ; c'est beau
тот = ce…-là, celui-là
столик = petite table
пригласить = inviter
гость = invité ; в гости = chez quelqu'un
прийти = venir, arriver (imperf. приходить)
разговаривать = discuter, converser
статья = article
текст = texte
зритель = spectateur
актер = acteur
женевский = de Genève
инженерный = d'ingénieurs
лозаннский = de Lausanne
иногда = parfois
редко = rarement
много = beaucoup
всегда = toujours
долго = longtemps
твой = ton, ta, tes
сказать = dire (imperf. говорить)
полка = étagère
март = mars
умереть = mourir
январь = janvier
август = août
ехать = aller en transport (en ce moment, dans une direction)
газета = journal
очки = lunettes
сумка = sac
класть = poser à plat (perf. положить)
ставить = poser debout (perf. поставить)
вешать = accrocher (perf. повесить)
сорок = quarante
третий = troisième
мальчик = garçon
статистика = statistique
немного = un peu
скучный = ennuyeux
платье = robe
костюм = costume
юго-восток = sud-est
река = rivière, fleuve
старший = aîné
глаз = œil
зеленый = vert
свободный = libre
отдыхать = se reposer
купить = acheter (imperf. покупать)
хлеб = pain
путешествовать = voyager
зима = hiver
гора = montagne
двести = deux cents
из = de, hors de (+ gén.)
мир = monde ; paix
многий = beaucoup de (многие = beaucoup de gens)
дома = à la maison (sans mouvement)
художник = peintre, artiste
правило = règle ; как правило = en général
полночь = minuit
однажды = un jour, une fois
ее = son, sa, ses (à elle) ; la, elle (pronom)
гимнастика = gymnastique
восемьдесят = quatre-vingts
девяностый = quatre-vingt-dixième
семидесятый = soixante-dixième
четвертый = quatrième
семьсот = sept cents
шестьдесят = soixante
шестьсот = six cents
еще = encore
цветок = fleur (pl. цветы)
восьмой = huitième
седьмой = septième
девятнадцатый = dix-neuvième
семнадцатый = dix-septième
четыреста = quatre cents
двенадцатый = douzième
встречаться = se retrouver, se voir
по-моему = à mon avis
рядом = à côté
грустный = triste ; мне грустно = je suis triste
падеж = cas (grammaire)
глагол = verbe
движение = mouvement ; глаголы движения = verbes de mouvement
организовывать = organiser
повторить = répéter
граница = frontière ; за границей = à l'étranger
поэтому = c'est pourquoi
здание = bâtiment
восточнославянский = slave oriental
украинский = ukrainien
белорусский = biélorusse
тоже = aussi
сегодня = aujourd'hui
мечтать = rêver (о + prép.)
холодный = froid ; холодно = il fait froid
холодно = il fait froid
наконец = enfin
стихотворение = poème
разный = différent, divers
дедушка = grand-père (masculin)
летний = d'été
июль = juillet
экзамен = examen
быстро = vite
пить = boire
кофе = café (masculin, indéclinable)
бутерброд = tartine, sandwich
ужин = dîner
учебник = manuel
словарь = dictionnaire
картина = tableau
вернуться = revenir, rentrer
только = seulement
преподавать = enseigner
политехнический = polytechnique
хирург = chirurgien
девушка = jeune fille
забыть = oublier
преступление = crime
наказание = châtiment
бегать = courir
оригинал = original ; в оригинале = en version originale
биологический = biologique ; биологический факультет = faculté de biologie
брать = prendre (perf. взять)
восемнадцатый = dix-huitième
двадцатый = vingtième
десятый = dixième
одиннадцатый = onzième
тринадцатый = treizième
четырнадцатый = quatorzième
шестнадцатый = seizième
двухтысячный = deux-millième (в двухтысячном году = en 2000)
понедельник = lundi
среда = mercredi ; milieu
четверг = jeudi
воскресенье = dimanche
восьмидесятый = quatre-vingtième
пятьдесят = cinquante
сороковой = quarantième
тридцатый = trentième
шестидесятый = soixantième
восьмисотый = huit-centième
двухсотый = deux-centième
девятисотый = neuf-centième
пятисотый = cinq-centième
семисотый = sept-centième
сотый = centième
сто = cent
триста = trois cents
трехсотый = trois-centième
четырехсотый = quatre-centième
шестисотый = six-centième
будущее = avenir
будущий = prochain, futur
февраль = février
апрель = avril
сентябрь = septembre
октябрь = octobre
ноябрь = novembre
декабрь = décembre
начаться = commencer (intransitif, perf.)
начинаться = commencer (intransitif)
нечего = rien à (нечего делать = il n'y a rien à faire)
ни = ni
село = village
матч = match
теплый = chaud, tiède
шесть = six
этаж = étage
часы = horloge, montre (pluriel seulement)
республика = république
рождество = Noël
все|PART = tous (все = tout le monde)
этот = ce, cet, cette
""")

PROPN = """
Андрей = André
Катя = Katia
Сергей = Sergueï
Лион = Lyon
Париж = Paris
Марсель = Marseille
Женева = Genève
Бордо = Bordeaux (indéclinable)
Россия = Russie
Беларусь = Biélorussie
Казахстан = Kazakhstan
Франция = France
Пушкин = Pouchkine
Толстой = Tolstoï
Ахматова = Akhmatova
Москва = Moscou
Чехов = Tchekhov
Достоевский = Dostoïevski
Маяковский = Maïakovski
Шарль = Charles
Голль = (de) Gaulle
Женевьева = Geneviève
Симона = Simone
Бовуар = (de) Beauvoir (nom de femme : indéclinable)
Нормандия = Normandie
Анна = Anna
Кавказ = Caucase
Алис = Alice (indéclinable)
Ги = Guy (indéclinable)
Аньес = Agnès (indéclinable)
Варда = Varda
Беатрис = Béatrice (indéclinable)
Бельгия = Belgique
Япония = Japon
Блез = Blaise
Паскаль = Pascal
Люмьер = Lumière
Рекс = Rex
Страсбург = Strasbourg
Кирилл = Cyrille
Мефодий = Méthode
Виктор = Victor
Гюго = Hugo (indéclinable)
Жюли = Julie (indéclinable)
Живерни = Giverny (indéclinable)
Муся = Moussia
Тамара = Tamara
Олег = Oleg
Жанна = Jeanne
Арк = (d')Arc
Иван = Ivan
Довиль = Deauville
Рим = Rome
Игорь = Igor
Италия = Italie
Мария = Marie
Кюри = Curie (indéclinable)
Рона = Rhône
Кыргызстан = Kirghizistan
Наполеон = Napoléon
Бонапарт = Bonaparte
Серов = Serov (peintre russe)
Берлин = Berlin
Роми = Romy (indéclinable)
Шнайдер = Schneider (nom de femme : indéclinable)
Вейль = Veil (nom de femme : indéclinable)
Марина = Marina
Франсуа = François (indéclinable)
Трюффо = Truffaut (indéclinable)
Ла-Рошель = La Rochelle
Эдит = Édith (indéclinable)
Пиаф = Piaf (nom de femme : indéclinable)
Альпы = Alpes
Испания = Espagne
Гоголь = Gogol
Булгаков = Boulgakov
Рождество = Noël
Республика = République
"""
for line in PROPN.strip().splitlines():
    k, v = line.split('=', 1)
    G[k.strip() + '|PROPN'] = v.strip()

# genre des noms propres quand l'analyseur se trompe (prénoms et noms français)
PGEN = {'Жюли': 'f', 'Аньес': 'f', 'Пиаф': 'f', 'Вейль': 'f', 'Бовуар': 'f', 'Шнайдер': 'f', 'Роми': 'f', 'Алис': 'f',
        'Эдит': 'f', 'Беатрис': 'f', 'Варда': 'f', 'Ги': 'm', 'Голль': 'm', 'Трюффо': 'm', 'Гюго': 'm', 'Кюри': 'f',
        'Живерни': 'n', 'Бордо': 'n', 'Довиль': 'm', 'Ахматова': 'f', 'Муся': 'f', 'Рона': 'f', 'Женевьева': 'f', 'Симона': 'f'}
# lemmes à afficher avec ё
YO = ['ребёнок', 'лёгкий', 'чёрный', 'зелёный', 'четвёртый', 'твёрдый', 'ковёр', 'актёр', 'учёба', 'ещё', 'её', 'тёплый',
      'трёхсотый', 'четырёхсотый', 'всё', 'жёлтый', 'тёмный']
Path(__file__).with_name('glosses.json').write_text(json.dumps({'G': G, 'PGEN': PGEN, 'YO': YO}, ensure_ascii=False, indent=0))
print(len(G), 'traductions')
