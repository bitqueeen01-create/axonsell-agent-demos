#!/usr/bin/env python3
"""AxonSell product-questions agent demo.
Answers ONLY from approved fictional product data. Unknown -> human handoff.
No external calls, no tool names, deterministic and testable.
"""
import json, re, sys
from pathlib import Path

DATA = json.loads((Path(__file__).parent / "product-data.json").read_text(encoding="utf-8"))
P = DATA["product"]

HANDOFF = {
    "en": "I do not have approved information for that. I will pass your question to a human. Please do not rely on a guess.",
    "fr": "Je n'ai pas d'information approuvée pour cela. Je transmets votre question à une personne. Ne vous fiez pas à une supposition.",
    "ar": "ليست لدي معلومات معتمدة عن ذلك. سأحوّل سؤالك إلى شخص مختص. لا تعتمد على أي تخمين.",
}

def matches(text, key):
    """Word-boundary match for Latin keywords so 'use' does not fire inside
    'cause' or 'used'. Arabic keywords keep substring matching."""
    if re.search(r"[\u0600-\u06FF]", key):
        return key in text
    return re.search(r"(?<!\w)" + re.escape(key) + r"(?:s|es)?(?!\w)", text) is not None

def any_match(text, keys):
    return any(matches(text, k) for k in keys)

def detect_lang(text):
    if re.search(r"[\u0600-\u06FF]", text):
        return "ar"
    fr = ["combien", "prix", "livraison", "ingrédients", "utiliser", "retour", "taille", "bonjour", "merci", "enceinte", "réduction", "reduction"]
    return "fr" if any_match(text.lower(), fr) else "en"

def answer(question):
    q = question.lower()
    lang = detect_lang(question)
    # Safety / unapproved topics always hand off first
    blocked = ["pregnant", "pregnancy", "enceinte", "grossesse", "حامل", "الحمل",
               "children", "child", "kids", "enfant", "bébé", "أطفال",
               "breastfeeding", "breastfeed", "allaitement", "الرضاعة",
               "allergic", "allergy", "allergie", "حساسية",
               "side effect", "effet secondaire", "آثار جانبية",
               "safe", "safety", "eczema", "acne", "cure", "treat", "treatment",
               "guarantee", "guaranteed", "garantie résultat",
               "discount", "code promo", "réduction", "تخفيض", "كود",
               "morocco", "maroc", "المغرب", "يعالج", "شفاء"]
    if any_match(q, blocked):
        return {"lang": lang, "action": "human_handoff", "answer": HANDOFF[lang], "source": None}

    intents = [
        (["price", "cost", "combien", "prix", "السعر", "كم"], {
            "en": f"The demo price is {P['price_eur']} EUR for {P['size_ml']} ml.",
            "fr": f"Le prix de démonstration est de {P['price_eur']} EUR pour {P['size_ml']} ml.",
            "ar": f"سعر العرض التجريبي هو {P['price_eur']} يورو لحجم {P['size_ml']} مل."}),
        (["ingredient", "ingrédient", "المكونات", "مكونات"], {
            "en": "Approved demo ingredients: " + ", ".join(P["ingredients"]) + ".",
            "fr": "Ingrédients approuvés de la démo : " + ", ".join(P["ingredients"]) + ".",
            "ar": "المكونات المعتمدة في العرض التجريبي: " + "، ".join(P["ingredients"]) + "."}),
        (["use", "apply", "applying", "usage", "utiliser", "appliquer", "استعمال", "استخدم"], {
            "en": P["usage"],
            "fr": "Appliquez 2 à 3 gouttes matin et soir sur une peau propre, avant la crème hydratante.",
            "ar": "ضعي قطرتين إلى ثلاث قطرات صباحا ومساء على بشرة نظيفة، قبل المرطب."}),
        (["ship", "shipping", "deliver", "delivery", "livraison", "التوصيل", "الشحن"], {
            "en": P["shipping"],
            "fr": "France uniquement dans cette démo : 3 à 5 jours ouvrés, 4,90 EUR, gratuit dès 50 EUR.",
            "ar": "فرنسا فقط في هذا العرض التجريبي: من 3 إلى 5 أيام عمل، 4.90 يورو، ومجاني فوق 50 يورو."}),
        (["return", "refund", "retour", "remboursement", "إرجاع", "استرجاع"], {
            "en": P["returns"],
            "fr": "Les articles non ouverts peuvent être retournés sous 30 jours dans cette politique de démonstration.",
            "ar": "يمكن إرجاع المنتجات غير المفتوحة خلال 30 يوما في سياسة هذا العرض التجريبي."}),
        (["size", "ml", "taille", "contenance", "الحجم", "مل"], {
            "en": f"The demo size is {P['size_ml']} ml.",
            "fr": f"La contenance de démonstration est de {P['size_ml']} ml.",
            "ar": f"حجم العرض التجريبي هو {P['size_ml']} مل."}),
    ]
    for keys, replies in intents:
        if any_match(q, keys):
            return {"lang": lang, "action": "answer", "answer": replies[lang], "source": "approved product-data.json"}
    return {"lang": lang, "action": "human_handoff", "answer": HANDOFF[lang], "source": None}

if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or input("Question: ")
    print(json.dumps(answer(question), ensure_ascii=False, indent=2))
