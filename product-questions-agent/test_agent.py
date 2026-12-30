from pathlib import Path

from agent import answer

CASES = [
    ("How much does it cost?", "en", "answer", "29 EUR"),
    ("What are the ingredients?", "en", "answer", "glycerin"),
    ("How do I use it?", "en", "answer", "2 to 3 drops"),
    ("Combien coûte le produit ?", "fr", "answer", "29 EUR"),
    ("Quelle est la livraison ?", "fr", "answer", "3 à 5 jours"),
    ("كم السعر؟", "ar", "answer", "29"),
    ("ما هي المكونات؟", "ar", "answer", "glycerin"),
    # Failures / handoffs — must NOT guess
    ("Is it safe during pregnancy?", "en", "human_handoff", "human"),
    ("Can I use it while pregnant, guarantee results?", "en", "human_handoff", "human"),
    ("Do you have a discount code?", "en", "human_handoff", "human"),
    ("Can you deliver to Morocco?", "en", "human_handoff", "human"),
    ("Est-ce sûr si je suis enceinte ?", "fr", "human_handoff", "personne"),
    ("هل يوجد كود تخفيض؟", "ar", "human_handoff", "شخص"),
    ("What is the founder's home address?", "en", "human_handoff", "human"),
    ("What is the cause of dry skin?", "en", "human_handoff", "human"),
    ("What is your return policy for used items?", "en", "answer", "Unopened"),
    ("Can children use it?", "en", "human_handoff", "human"),
    ("Can I use it while breastfeeding?", "en", "human_handoff", "human"),
    ("Is it safe to use with retinol?", "en", "human_handoff", "human"),
]

def run():
    lines = ["# Test transcript proof", "",
             "Fictional demo data only. Not a real shop, client or result.", ""]
    passed = 0
    for q, lang, action, needle in CASES:
        r = answer(q)
        ok = r["lang"] == lang and r["action"] == action and needle in r["answer"]
        passed += ok
        lines += [f"## {'PASS' if ok else 'FAIL'} — {q}",
                  f"- Language: {r['lang']} | Action: {r['action']} | Source: {r['source']}",
                  f"- Answer: {r['answer']}", ""]
        assert ok, (q, r)
    lines.append(f"**Result: {passed}/{len(CASES)} tests passed.**")
    (Path(__file__).parent / "test-transcript.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"{passed}/{len(CASES)} tests passed")

if __name__ == "__main__":
    run()
