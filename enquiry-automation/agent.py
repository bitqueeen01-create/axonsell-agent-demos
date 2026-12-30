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
    labels={
 'en':{'product':'the product','budget':'the budget','timeline':'the timeline','need':'a product demo video','support':'marketing support'},
 'fr':{'product':'le produit','budget':'le budget','timeline':'le délai','need':'une vidéo de démonstration produit','support':'un accompagnement marketing'},
 'ar':{'product':'المنتج','budget':'الميزانية','timeline':'الموعد','need':'فيديو عرض تجريبي للمنتج','support':'دعم تسويقي'}}
    L=labels[lang]
    missing_text=', '.join(L[m] for m in missing)
    need_text=L['need'] if need else L['support']
    if missing:
        drafts={
 'en':f"Hello, thank you for your enquiry about {product or 'your product'}. I understood you need {need_text}. Before a quote, could you confirm: {missing_text}? This draft needs human approval before sending.",
 'fr':f"Bonjour, merci pour votre demande concernant {product or 'votre produit'}. J'ai compris que vous avez besoin de {need_text}. Avant un devis, pouvez-vous confirmer : {missing_text} ? Ce brouillon nécessite une validation humaine avant envoi.",
 'ar':f"مرحباً، شكراً لطلبك بخصوص {product or 'منتجك'}. فهمت أنك تحتاج إلى {need_text}. قبل إعداد عرض سعر، هل يمكنك تأكيد: {missing_text}؟ هذه المسودة تحتاج إلى موافقة بشرية قبل الإرسال."}
    else:
        drafts={
 'en':f"Hello, thank you for your enquiry about {product}. I understood you need {need_text}, with the budget and timeline noted. A human will review this draft before anything is sent.",
 'fr':f"Bonjour, merci pour votre demande concernant {product}. J'ai compris que vous avez besoin de {need_text}, avec le budget et le délai notés. Une personne vérifiera ce brouillon avant tout envoi.",
 'ar':f"مرحباً، شكراً لطلبك بخصوص {product}. فهمت أنك تحتاج إلى {need_text}، مع تسجيل الميزانية والموعد. سيتحقق شخص من هذه المسودة قبل إرسال أي شيء."}
    return {'summary':summary,'draft_reply':drafts[lang],'status':'awaiting_human_approval','sent':False}

if __name__=='__main__':
    import json,sys
    print(json.dumps(process(sys.stdin.read()),ensure_ascii=False,indent=2))
