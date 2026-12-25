"""White Gold v9 sound plan: writes build_v9/c*/proj/sfx.json and build_v9/audio/music_v9/cueplan.json.
Always rebuilt from build_v8 and audio/music_v7, so it is safe to rerun.   Run from episodes/ep-003-guano:  python final_v9/sound_plan.py"""
import json,os,pathlib,shutil
OLD,NEW='build_v8','build_v9'
def old(ch): return json.load(open(f'{OLD}/{ch}/proj/sfx.json',encoding='utf8'))
def c(t,s,g,n,**k): return dict(t=round(t,3),sfx=s,gain_db=g,note=n,**k)
def keep(ch,times,shift=0.0):
    L={x['t']:x for x in old(ch)}; miss=set(times)-set(L); assert not miss,(ch,miss)
    return [dict(L[t],t=round(t+shift,3)) for t in times]
Q,A,L6=9.44,-90.3,-307/30      # how far the unchanged questions, Atacama and coda scenes moved
S={}
S['c1']=[c(0.45,'paper_rustle',-10,'map of England settles, then pushes in on Birmingham'),
 c(5.3,'crowd_angry',-2,'the riot: angry crowd, under the voice',dur=6.5),c(5.3,'crowd_angry',1,'the riot swells as it starts',dur=2.7),c(5.7,'fire',-6,'torches',dur=2.4),c(6.98,'glass_smash',-9,'first stone through the bakery window'),
 c(7.5,'glass_smash',-11,'second stone'),c(7.78,'thud',-9,'a thrown torch lands on the roof'),c(7.75,'fire',-5,'the roof burns',dur=4.0),
 c(8.15,'paper_slide',-8,'bread price card'),c(8.95,'coins',-9,'the price goes up: three coins, then six'),c(9.45,'coins',-9,'the price goes up: six coins'),
 c(13.95,'paper_slide',-7,'the book comes off the desk'),c(16.1,'paper_rustle',-7,'the book opens'),
 *[c(t,'thud',-17,f'people row {i+1}') for i,t in enumerate((19.3,21.25,21.92,22.74,23.72))],
 *[c(t,'thud',-17,f'food row {i+1}') for i,t in enumerate((25.32,27.48,28.24,29.16,30.08))],
 c(31.9,'paper_rustle',-12,'sixteen people, five loaves'),c(36.7,'stamp',-9,'red cross over the book: he was wrong'),
 c(37.45,'paper_slide',-10,'globe placed'),c(38.75,'paper_slide',-9,'over 8 billion card'),c(46.65,'paper_rustle',-13,'the question mark travels to Peru'),
 c(51.9,'waves',-13,'sea under the three islands',dur=10.0),c(55.7,'coins',-9,'gold line runs ashore: made Peru rich'),c(59.44,'stamp',-4,'DEFAULT · 1876 stamp on the mainland'),
 *keep('c1',(58.4,61.2,66.75),Q)]
S['c2']=keep('c2',(0.84,2.1,3.3,4.8,5.65,8.5,10.8,12.2,13.85))+[c(18.8,'paper_slide',-6,'map of England and Wales placed'),
 c(20.1,'thud',-17,'first figures land on the map'),c(25.35,'paper_rustle',-7,'the screen splits: 1801 and 1851'),c(26.75,'thud',-15,'the second nine arrive'),
 *keep('c2',(28.7,33.85,36.95,39.4,43.2,44.7,50.15,58.0))]
S['c3']=keep('c3',(0.8,))+[dict(keep('c3',(21.5,))[0],t=22.0),c(33.75,'paper_rustle',-11,'nitrogen tokens fill the white mountain'),c(34.5,'paper_rustle',-13,'more nitrogen'),
 *[dict(x,t=36.16) for x in old('c3') if x['t']==33.7],c(36.9,'gulls',-13,'birds over the peak, through the pause',dur=2.6)]
S['c3']+=[dict(x,t=round(x['t']+82/30,3)) for x in old('c3') if 39.2<=x['t']<=124.6]
S['c3']+=[c(135.5,'paper_slide',-10,'Lima skyline placed'),c(136.55,'coins',-11,'the money pours into Lima'),c(137.2,'coins',-13,'and piles up'),c(137.95,'thud',-14,'the question lands on the hoard')]
S['c4']=[c(2.9,'paper_slide',-7,'the enslaved, decree 1854'),c(4.32,'chain',-10,"the chain breaks on 'ended'"),c(5.2,'paper_slide',-10,'the tax paper'),c(7.75,'paper_rustle',-9,'the tax is crossed out'),
 c(9.5,'coins',-7,'coins run from the guano seal to the slave owners'),*keep('c4',(17.45,22.1,28.1)),
 c(35.25,'paper_slide',-10,'Pardo at his desk'),c(37.85,'quill',-10,'he does the sums'),c(40.6,'clock_tick',-13,'hourglass, 10–12 years (bed)',dur=5.2),c(43.05,'paper_slide',-9,'quote card: This cannot be eternal'),
 c(47.45,'thud',-14,'the viaduct goes up, arch by arch'),c(47.89,'thud',-14,'third arch'),c(48.33,'thud',-14,'fifth arch'),
 c(52.05,'paper_rustle',-11,'guano heap placed'),c(52.75,'paper_slide',-9,'London bank placed'),c(53.7,'coins',-9,'borrowed money'),c(56.62,'stamp',-9,'first London loan'),c(57.0,'stamp',-9,'second London loan'),
 c(58.55,'paper_slide',-9,'over £30 million'),c(60.2,'chain',-10,'the guano heap is chained up as security'),c(63.0,'coins',-11,'the money goes into railways'),
 c(66.02,'thud',-7,'the barrier drops: stopped'),c(66.32,'stamp',-9,'STOPPED PARTWAY'),c(69.1,'gulls',-14,'birds lift off as the islands are stripped (bed)',dur=6.0),c(72.95,'paper_rustle',-11,'the export bar falls'),
 c(77.7,'coins',-13,'income streams into the loan contract'),c(79.57,'stamp',-9,'INTEREST DUE'),c(82.5,'paper_slide',-7,'Pardo, president 1872–1876'),c(83.5,'paper_slide',-11,'spending cut'),c(84.7,'coins',-12,'taxes raised'),
 c(89.17,'stamp',-3,'DEFAULT · 1876 lands on the drained gauge'),c(92.25,'paper_slide',-10,'hourglass card'),c(94.7,'gulls',-14,'the birds leave',dur=2.4),c(95.0,'paper_rustle',-11,'the white mountain is dug away'),
 *keep('c4',(192.75,196.3,201.95,205.95),A)]
S['c5']=old('c5')
S['c6']=[x for x in old('c6') if x['t']<80]+[c(82.0,'paper_slide',-9,'treasure chest and white heap on the ledger'),c(84.95,'coins',-9,'the treasury empties'),c(85.45,'coins',-11,'the last coins'),
 c(87.65,'paper_rustle',-10,'the mountain is scraped to bare stone')]+[dict(x,t=round(x['t']+L6,3)) for x in old('c6') if x['t']>100]
for ch,L in S.items():
    L.sort(key=lambda x:x['t']); json.dump(L,open(f'{NEW}/{ch}/proj/sfx.json','w',encoding='utf8'),indent=1,ensure_ascii=False); print(ch,len(L),'effects')

# ---------------- music: the v7 score, phrase by phrase, on the v9 clock (film seconds). Silent on verdict lines, [PAUSE]s and chapter turns, as before.
src,dst=pathlib.Path('audio/music_v7'),pathlib.Path(NEW)/'audio/music_v9'; (dst/'clips').mkdir(parents=True,exist_ok=True)
for f in ('prompts.json','clips.json','analysis.json'): shutil.copy2(src/f,dst/f)
for f in (src/'clips').glob('*.wav'):
    if not (dst/'clips'/f.name).exists(): os.link(f,dst/'clips'/f.name)
cp=json.load(open(src/'cueplan.json',encoding='utf8')); start={x['id']:x['start_frame']/30 for x in json.load(open(f'{NEW}/plan.json'))}
def ph(ch,a,b,phases,note,decay=1.6,**k): s=start[ch]; return dict({'in':round(s+a,3),'out':round(s+b,3),'phases':[[v,round(s+t,3)] for v,t in phases],'end':'resolve','decay':decay,'note':note},**k)
def seq(ch,*items): return [[f,round(start[ch]+t,3),*r] for f,t,*r in items]
cp['chapters']=[
 {'cue':'c1','phrases':[ph('c1',0,60.95,[('sparse',0),('warm',37.5)],"England, the riot, the book, he was wrong; chord under 'bankruptcy'"),ph('c1',61.94,83.94,[('end',61.94)],'three questions and the five chapters')]},
 {'cue':'c2','phrases':[ph('c2',0.2,57.4,[('rustic',0.2),('tension',18.7),('hollow',41.7)],"silent on 'They weren't snow' and through the turn")]},
 {'cue':'c3A','phrases':[ph('c3',0.17,29.17,[('airy',0.17)],"coast and birds; silent from 'What looked like snow' through 'Guano.' and its pause"),
   ph('c3',39.3,70.8,[('airy',39.3),('build',60.4)],'fifteen storeys, the 1802 sample; silent pause'),ph('c3',71.7,138.3,[('build',71.7),('buoyant',98.9)],"the boom, up to the money pouring into Lima; silent on 'The question was what Peru would do with it.'",decay=1.5)]},
 {'cue':'c4','phrases':[ph('c4',0.19,75.1,[('clockwork2',0.19),('tight2',34.6)],"spending, Pardo's warning, the loans, the vanishing mountain"),
   ph('c4',75.65,85.8,[('grave',75.65)],"interest and Pardo's cuts; silent on 'It was too late. In 1876, Peru defaulted.'",decay=1.3),
   ph('c4',90.08,97.9,[('weight',90.08)],'low strings after DEFAULT 1876, centuries against thirty years; silent pause',decay=1.4,seq=seq('c4',('c4_weight_s67',90.08,False))),
   ph('c4',98.83,107.2,[('bleak',98.83)],"Europe's farms turn to nitrate",decay=1.4),
   ph('c4',103.95,117.33,[('weight',103.95)],'low strings land on the 1879 war arrows',seq=seq('c4',('c4_weight_s61',106.13,True,4)))]},
 {'cue':'c5','phrases':[ph('c5',0.2,54.37,[('tense',0.2),('discovery',35.77)],'as v7'),ph('c5',55.22,76.77,[('discovery',55.22)],'as v7'),ph('c5',80.27,90.37,[('question',80.27)],'as v7')]},
 {'cue':'c6','phrases':[ph('c6',0.21,79.7,[('nordic',0.21)],'as v7'),ph('c6',81.53,89.85,[('solemn',81.53)],'the cost: empty treasury, bare stone',decay=1.4),
   ph('c6',89.9,134.67,[('warm_end',89.9)],"the rocks today; last chord under 'a year'",decay=2.0,floor_db=60)]}]
cp['_doc']=cp['_doc'].replace('Score v7 for ep-003.','Score v7 for ep-003, re-timed for the v9 cut by final_v9/sound_plan.py.')
json.dump(cp,open(dst/'cueplan.json','w',encoding='utf8'),indent=1,ensure_ascii=False)
for x in cp['chapters']:
    for p in x['phrases']: print(x['cue'],p['in'],'->',p['out'],[v for v,_ in p['phases']])
