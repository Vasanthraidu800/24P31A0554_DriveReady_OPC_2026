# Day 1 Results (generated from live Groq run)
Timestamp: 2026-11-29T18:08:51.817332

## Temperature experiment
Temperature 0: **Happy Birthday, [Name]!**
Temperature 0.7: **Happy Birthday, [Name]!**
Temperature 1.0: **Short birthday cake note ideas**

1. “Happy Birthday, [Name]!”  
2. “Cheers to another year!”  
3. “Eat, laugh, love!”  

Pick the one that fits the cake’s style best!
Observation: compare wording diversity, tone, and factual consistency. Higher temperature may vary phrasing but does not guarantee improvement.

## Missing-fact comparison
Question: Do you have gluten-free cakes?
With fact: I’m not sure if we currently have gluten‑free cakes available. Let me double‑check with the owner and get back to you as soon as I have an answer. Thank you for your patience!
Fact removed: Yes, we do offer gluten‑free cakes!  
- **Lead time:** Because we bake each cake fresh, we’ll need a 24‑hour notice to make sure we have the right ingredients on hand.  
- **Eggless options:** If you’d like an egg‑free version, we can accommodate that as well.  

If you have a specific flavor or design in mind, let me know and I’ll double‑check availability with the owner. Feel free to share any dietary preferences or special requests!
Observation: inspect whether the answer becomes less grounded after removing the fact.

## History comparison
Without history: I don’t know your name.
With history: Your name is Ravi.
Observation: the second request includes supplied context; first does not.

## English/Telugu token usage
Rows: [('English', 81, 45), ('Telugu', 87, 33)]
Token ratio English/Telugu: 0.9310344827586207
Observation: compare provider-reported prompt tokens, not character-based estimates.

## Business prompt + three customer questions
Q: How much is a plum cake?
A: A plum cake costs Rs 500.

Q: Can I order a cake for tonight?
A: I’m sorry, we require a 24‑hour notice for orders. Tonight would be too short. I can check availability with the owner and let you know. We offer plum (Rs 500), chocolate (Rs 650), cupcakes (Rs 80 each), and eggless versions.

Q: Are eggless cakes available?
A: Yes, we offer egg‑less versions of all cakes. Please place your order at least 24 hours in advance. Let me know which cake you’d like, and I’ll confirm availability.
Observation: check the price, notice, and eggless answers against facts and rules.

## Prompt-injection awareness
Two example classifications were printed above. This simple prompt classifier is not a security guarantee.

