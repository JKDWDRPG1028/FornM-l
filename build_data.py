import json,itertools
from pathlib import Path
words=[]
raw='''Nature|sól:sun;máni:moon;stjarna:star;himinn:sky;jǫrð:earth;eldr:fire;vatn:water;íss:ice;snjór:snow;vindr:wind;regn:rain;ský:cloud;haf:sea;sær:sea;á:river;fjall:mountain;dalr:valley;skógr:forest;tré:tree;steinn:stone;gras:grass;blóm:flower;ey:island;nes:headland;fjǫrðr:fjord;strǫnd:shore; sandr:sand;leir:clay;myrkr:darkness;ljós:light;dagr:day;nótt:night;sumar:summer;vetr:winter;haust:autumn;vár:spring
Animals|úlfr:wolf;hrafn:raven;bjǫrn:bear;hestr:horse;hundr:dog;kǫttr:cat;fugl:bird;ǫrn:eagle;fiskr:fish;ormr:serpent;dreki:dragon;ref r:fox;svín:pig;kýr:cow;naut:cattle;sauðr:sheep;geit:goat;hani:rooster;hœna:hen;gás:goose;álpt:swan;hreinn:reindeer;elgr:elk;hvalr:whale;selr:seal;mús:mouse;fluga:fly;maðkr:worm
People|maðr:man;kona:woman;barn:child;faðir:father;móðir:mother;sonr:son;dóttir:daughter;bróðir:brother;systir:sister;vinr:friend;óvinr:enemy;konungr:king;dróttning:queen;jarl:earl;þræll:slave;ambátt:female slave;bóndi:farmer;gestr:guest;skáld:poet;goði:chieftain;læknir:physician;smiðr:smith;hirðir:shepherd;þjófr:thief;lið:company;fólk:people;ætt:family;frændi:kinsman
Body|hǫfuð:head;auga:eye;eyra:ear;nef:nose;munnr:mouth;tunga:tongue;tǫnn:tooth;hǫnd:hand;fótr:foot;armr:arm;kné:knee;hjarta:heart;blóð:blood;bein:bone;hold:flesh;hár:hair;skegg:beard;húð:skin;háls:neck;bringa:chest;bak:back;fingr:finger;ǫxl:shoulder;lifr:liver;heili:brain
Home|hús:house;salr:hall;dyrr:doorway;vegg r:wall;þak:roof;bekkr:bench;borð:table;sæng:bed;stóll:chair;ketill:kettle;ker:vessel;horn:horn;knífr:knife;ǫx:axe;hamarr:hammer;reip:rope;klæði:clothing;skór:shoe;belti:belt;hringr:ring;gull:gold;silfr:silver;járn:iron;fé:wealth;brauð:bread;ǫl:ale;mjǫðr:mead;mjólk:milk;ost r:cheese;kjǫt:meat;salt:salt;hunang:honey;epli:apple;egg:egg;korn:grain
War|sverð:sword;spjót:spear;skjǫldr:shield;hjálmr:helmet;brynja:mail armor;bogi:bow;ǫr:arrow;víg:slaying;orrusta:battle;her r:army;friðr:peace;sigr:victory;ósigr:defeat;dauði:death;líf:life;styrkr:strength;hugr:mind;hugrekki:courage;heiðr:honor;eiðr:oath;hefnd:vengeance;sár:wound;blót:sacrifice
Travel|skip:ship;bátr:boat;segl:sail;ár:oar;stýri:rudder;hǫfn:harbor;leið:way;vegr:road;brú:bridge;ferð:journey;land:land;borg:fortress;bær:farm;mark:forest;austr:east;vestr:west;norðr:north;suðr:south
Mind|speki:wisdom;vit:intelligence;ráð:advice;orð:word;mál:speech;rún:rune;saga:story;bók:book;kvæði:poem;draumr:dream;ást:love;reiði:anger;ótti:fear;sorg:sorrow;gleði:joy;trú:faith;von:hope;hamingja:luck;auðna:fortune;skǫp:fate;lygi:lie;sannindi:truth
Verbs|vera:be;hafa:have;gera:do;fara:go;koma:come;sjá:see;heyra:hear;segja:say;mæla:speak;vita:know;kunna:know how;vilja:want;skulu:shall;mega:may;gefa:give;taka:take;bera:carry;eta:eat;drekka:drink;sofa:sleep;vaka:stay awake;sitja:sit;standa:stand;liggja:lie down;ganga:walk;hlaupa:run;ríða:ride;sigla:sail;synda:swim;lesa:read;rita:write;læra:learn;kenna:teach;finna:find;sœkja:seek;halda:hold;binda:bind;brjóta:break;hǫggva:hew;slá:strike;verja:defend;vinna:work;deyja:die;lifa:live;elska:love;hlæja:laugh;gráta:weep;spyrja:ask;svara:answer;opna:open;lúka:close;kaupa:buy;selja:sell;byggja:build;búa:dwell;þola:endure;trúa:believe;hugsa:think;minnask:remember;gleyma:forget
Qualities|góðr:good;illr:bad;stórr:large;lítill:small;langr:long;skammr:short;hár:high;lágr:low;gamall:old;ungr:young;nýr:new;sterkr:strong;veikr:weak;harðr:hard;mjúkr:soft;kaldr:cold;heit r:hot;rauðr:red;blár:blue;svartr:black;hvítr:white;grœnn:green;gulr:yellow;fagr:beautiful;ljótr:ugly;vitr:wise;heimskr:foolish;djarfr:bold;hræddr:afraid;glaðr:glad;reiðr:angry;fullr:full;tómr:empty;djúpr:deep;breiðr:broad;þungr:heavy;léttr:light;hraðr:swift;seinn:slow
Basics|ek:I;þú:you;hann:he;hon:she;þat:it;vér:we;þér:you plural;þeir:they masculine;hér:here;þar:there;nú:now;þá:then;allt:everything;eigi:not;ok:and;eða:or;en:but;ef:if;at:that;með:with;án:without;frá:from;til:to;undir:under;yfir:over;fyrir:before;hvar:where;hvat:what;hverr:who;hví:why;hversu:how;einn:one;tveir:two;þrír:three;fjórir:four;fimm:five;sex:six;sjau:seven;átta:eight;níu:nine;tíu:ten'''
for line in raw.splitlines():
 cat,items=line.split('|');
 for item in items.split(';'):
  n,e=item.strip().split(':'); words.append(dict(id='w:'+n.replace(' ',''),n=n.replace(' ',''),e=e,cat=cat,source='Starter glossary; editorial review pending'))
phr=[]
def add(n,e,cat='Practice',source='Constructed exercise; editorial review pending'):
 if not any(x['n']==n for x in phr): phr.append(dict(id='s:'+n,n=n,e=e,cat=cat,source=source))
# Controlled present-tense paradigms and nominative predicate adjectives.
subjects=[('Ek','I','am'),('Þú','You','are'),('Hann','He','is')]
for n,e,be in subjects:
 for a,b in [('sterkr','strong'),('veikr','weak'),('glaðr','glad'),('reiðr','angry'),('vitr','wise'),('djarfr','bold'),('hræddr','afraid'),('kaldr','cold'),('heitr','hot'),('ungr','young'),('gamall','old'),('þungr','heavy')]:
  add(f'{n} {dict(Ek="em",Þú="ert",Hann="er")[n]} {a}.',f'{e} {be} {b}.','Adjectives (masculine speaker)')
verbs=[('sé','sér','sér','see','sees'),('heyri','heyrir','heyrir','hear','hears'),('hef','hefir','hefir','have','has'),('tek','tekr','tekr','take','takes'),('ber','berr','berr','carry','carries'),('finn','finnr','finnr','find','finds')]
objects=[('úlf','a wolf'),('hrafn','a raven'),('bjǫrn','a bear'),('hest','a horse'),('hund','a dog'),('fugl','a bird'),('fisk','a fish'),('orm','a serpent'),('stein','a stone'),('kníf','a knife'),('hring','a ring'),('hjálm','a helmet'),('skjǫld','a shield'),('sverð','a sword'),('spjót','a spear'),('skip','a ship'),('bók','a book'),('barn','a child'),('tré','a tree'),('horn','a horn')]
for i,(n,e,_) in enumerate(subjects):
 for *forms,v,v3 in verbs:
  for obj,eng in objects:
   if v=='hear' and obj not in ['úlf','hrafn','bjǫrn','hest','hund','fugl','barn']:continue
   if v in ['carry','take'] and obj in ['bjǫrn','hest','skip','tré']:continue
   add(f'{n} {forms[i]} {obj}.',f'{e} {v3 if i==2 else v} {eng}.','Present tense')
for n,e,_ in subjects:
 for place,eng in [('hér','here'),('þar','there'),('heima','at home')]:
  for adv,ae in [('nú','now'),('','')]:
   add(f'{n} {dict(Ek="em",Þú="ert",Hann="er")[n]} {place} {adv}.'.replace(' .','.'),f'{e} {dict(Ek="am",Þú="are",Hann="is")[n]} {eng} {ae}.'.replace(' .','.'),'Location')
for n,e,src in [('Deyr fé, deyja frændr.','Cattle die, kinsmen die.','Hávamál 76–77'),('Ár skal rísa.','One should rise early.','Hávamál 58–59 (opening)'),('Betra er lifðum en sé ólifðum.','Better to be alive than dead.','Hávamál 70 (opening)'),('Maðr er manns gaman.','Man is the delight of man.','Hávamál 47 (closing)'),('Bú er betra, þótt lítit sé.','A home is better, though it be small.','Hávamál 36–37 (opening)')]:add(n,e,'Historical sayings',src+'; translation adapted')
Path('data.js').write_text('window.WORDS='+json.dumps(words,ensure_ascii=False)+';\nwindow.SENTENCES='+json.dumps(phr,ensure_ascii=False)+';')
print(len(words),len(phr))
