# AxonSell AI Marketing Agent Demos

Independent, clearly labelled demos by AxonSell. Fictional data. Not client work. No sales results claimed.

AxonSell is a portfolio showcase for AI marketing agents, product demos and practical automation for online businesses selling digital products, physical products and services, in English, French and Arabic.

These repository demos use small Python workflows and approved fictional data to show the rules, handoffs and approval stops. They are not a production AI model or a live customer system, and they need no API key and no real customer data.

Website: [AxonSell](https://axonsell.com/)
Service page: [AI marketing agents](https://axonsell.com/ai-marketing-agents/)

## AI agent demos for online businesses

### Product Questions Agent

Answers customer product questions only from approved product information. Unknown, medical, pregnancy, children, breastfeeding, allergy, side-effect, discount and out-of-area questions go to a human instead of guessing.

Checked result on 30 December 2026: 19 of 19 product-question tests passed, including human-handoff cases.

Example: the question "Can I use it while breastfeeding?" returns a human handoff, not usage instructions.

Live demo: [Product Questions Agent demo](https://axonsell.com/examples/product-questions-agent/)
Version française : [démo agent questions produit](https://axonsell.com/fr/exemples/agent-questions-produit/)
Code: [`product-questions-agent/`](product-questions-agent/)

### Enquiry Automation

Turns a fictional enquiry into a summary, missing-information list and draft reply, then waits for human approval. Nothing is sent automatically.

Checked result on 30 December 2026: 5 of 5 enquiry automation tests passed, in English, French and Arabic.

Example: a complete enquiry is summarised with product, need, budget and timeline, and the draft reply stays awaiting human approval with nothing sent.

Live demo: [Enquiry Automation demo](https://axonsell.com/examples/enquiry-automation/)
Version française : [démo automatisation des demandes](https://axonsell.com/fr/exemples/automatisation-demandes/)
Code: [`enquiry-automation/`](enquiry-automation/)

## Run the tests

Python 3.8 or newer, standard library only, nothing to install.

```bash
python3 product-questions-agent/test_agent.py
python3 enquiry-automation/test_agent.py
```

## Limits and human handoff

These demos use fictional data. A real version needs approved business information, a human handoff route and testing before launch. No fully autonomous sales and no unsupervised customer communication.

## Portfolio status and contact

AxonSell is currently a portfolio showcase. This repository and website do not take online sales or payment. Future services are subject to business registration and a written quote. To discuss a possible project, message AxonSell on LinkedIn through https://axonsell.com/ . Please do not send real customer data for a demo.

## Licence

Copyright 2026 AxonSell. This code is published for portfolio review. No licence to copy, reuse or redistribute it is granted unless AxonSell agrees in writing.
