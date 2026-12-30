from agent import process
cases=[
 ("Hello I sell a serum, need a demo video, budget 500 EUR, timeline 2 weeks",'en',[]),
 ("Bonjour je vends un sérum, démo, budget 500 euros, deux semaines",'fr',[]),
 ("مرحباً أبيع سيروم وأحتاج عرض تجريبي، الميزانية 500 يورو، أسبوعين",'ar',[]),
 ("Hello I need marketing help",'en',['product','budget','timeline']),
 ("Bonjour je vends une formation",'fr',['budget','timeline']),
]
for text,lang,missing in cases:
    r=process(text); assert r['summary']['language']==lang,r; assert r['summary']['missing']==missing,r; assert r['status']=='awaiting_human_approval'; assert r['sent'] is False
    assert set(r['summary'])=={'language','product','need','budget_eur','timeline','missing'},r
    approval={'en':'human','fr':'humaine','ar':'بشرية'}[lang]
    assert approval in r['draft_reply'] or 'personne' in r['draft_reply'] or 'شخص' in r['draft_reply'],r
    if not missing:
        assert r['summary']['budget_eur'] and r['summary']['timeline'] and r['summary']['product'],r
print(f"{len(cases)}/{len(cases)} tests passed")
