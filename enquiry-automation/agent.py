"""AxonSell enquiry automation demo. Fictional data only. Never sends."""
import re

def detect(text):
    t=text.lower()
    if re.search(r'[\u0600-\u06FF]',text): return 'ar'
    if any(w in t for w in ['bonjour','je vends','semaine','merci']): return 'fr'
    return 'en'

def process(enquiry):
    text=enquiry.strip(); lang=detect(text); t=text.lower()
    budget=re.search(r'(\d[\d\s.,]*)\s*(€|eur|euros?|يورو)',t)
    timeline=None
    for k,v in [('2 weeks','2 weeks'),('deux semaines','2 weeks'),('أسبوعين','2 weeks'),('next month','next month'),('mois prochain','next month')]:
        if k in t: timeline=v
    product=None
    for k in ['serum','sérum','سيروم','course','formation','دورة','app','application','تطبيق']:
        if k in t: product=k
    need='product demo video' if any(x in t for x in ['demo','démo','عرض']) else None
    missing=[]
    if not product: missing.append('product')
    if not budget: missing.append('budget')
    if not timeline: missing.append('timeline')
    summary={'language':lang,'product':product,'need':need,'budget_eur':budget.group(1).strip() if budget else None,'timeline':timeline,'missing':missing}
    drafts={
 'en':f"Hello, thank you for your enquiry about {product or 'your product'}. I understood you need {need or 'marketing support'}. Before a quote, could you confirm: {', '.join(missing) if missing else 'the product link and your buyer'}? This draft needs human approval before sending.",
 'fr':f"Bonjour, merci pour votre demande concernant {product or 'votre produit'}. J'ai compris que vous avez besoin de {need or 'un accompagnement marketing'}. Avant un devis, pouvez-vous confirmer : {', '.join(missing) if missing else 'le lien produit et votre acheteur'} ? Ce brouillon nécessite une validation humaine avant envoi.",
 'ar':f"مرحباً، شكراً لطلبك بخصوص {product or 'منتجك'}. فهمت أنك تحتاج إلى {need or 'دعم تسويقي'}. قبل إعداد عرض سعر، هل يمكنك تأكيد: {', '.join(missing) if missing else 'رابط المنتج والمشتري المستهدف'}؟ هذه المسودة تحتاج إلى موافقة بشرية قبل الإرسال."}
    return {'summary':summary,'draft_reply':drafts[lang],'status':'awaiting_human_approval','sent':False}

if __name__=='__main__':
    import json,sys
    print(json.dumps(process(sys.stdin.read()),ensure_ascii=False,indent=2))
