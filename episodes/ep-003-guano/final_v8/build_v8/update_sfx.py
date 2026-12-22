"""v8 sound cues: v7 lists plus the changes the new pictures need. Always rebuilt from build_v7, so it is safe to rerun."""
import json
def c(t,s,g,n,**k): return dict(t=t,sfx=s,gain_db=g,note=n,**k)
MOVE={'c3':{47.4:45.8,102.9:102.25},'c4':{},'c5':{},'c6':{72.0:72.6}}
DROP={'c3':[],'c4':[],'c5':[5.6],'c6':[]}
ADD={'c3':[c(42.2,'paper_slide',-11,'terraced field and farmers placed'),c(56.25,'paper_rustle',-12,'locked pairs crossed out over the crops'),
  c(74.65,'thud',-13,'first cargo lands in England'),c(106.55,'paper_slide',-11,'three bags of profit: two go to Peru'),
  c(118.2,'gulls',-16,'seabirds gather over Lima',dur=4.0),c(120.4,'coins',-13,'droppings turn to coins'),c(122.95,'coins',-13,'coins stack up beside each agent'),
  c(138.4,'thud',-10,'the men start to dig'),c(163.25,'thud',-12,'elephant brings the see-saw level')],
 'c4':[c(4.45,'chain',-10,"the chain breaks on 'ended'"),c(66.9,'chain',-10,'the guano heap is chained up as security'),
  c(116.6,'coins',-13,'income streams into the loan contract'),c(148.35,'flag',-13,'state flags go up over the nitrate works'),c(192.75,'thud',-12,'nitrate sack lands')],
 'c5':[c(1.45,'paper_slide',-11,'1898 year card placed'),c(85.7,'paper_slide',-11,"Haber's machine returns under 1909")],
 'c6':[c(47.1,'coins',-14,'each year three new coins are earned'),c(56.3,'paper_rustle',-11,'the stack of bills builds up'),c(60.55,'thud',-13,'the balance tips: not quite fair'),
  c(68.3,'sword',-14,'two sabres cross: years of civil war'),c(94.7,'paper_rustle',-12,'the mountain is scraped to bare stone'),c(111.55,'paper_slide',-11,'island cutaway placed'),
  c(114.85,'paper_slide',-13,'ruler laid against the layer'),c(121.4,'gulls',-17,'the flock lifts off',dur=5.0),c(126.9,'paper_rustle',-12,'the old mountain goes, layer by layer'),
  c(138.85,'thud',-15,'one layer'),c(140.45,'thud',-15,'two'),c(141.85,'thud',-15,'three')]}
for ch in MOVE:
    L=json.load(open(f'../build_v7/{ch}/proj/sfx.json',encoding='utf8'));T={x['t'] for x in L}
    assert set(MOVE[ch])|set(DROP[ch])<=T,ch
    L=[dict(x,t=MOVE[ch].get(x['t'],x['t'])) for x in L if x['t'] not in DROP[ch]]+ADD[ch];L.sort(key=lambda x:x['t'])
    json.dump(L,open(f'{ch}/proj/sfx.json','w',encoding='utf8'),indent=1,ensure_ascii=False);print(ch,len(L))
