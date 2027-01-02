---
title: U.S. Legal Ontology
description: "Describe legal authority, jurisdiction and proceedings."
document-type: reference
repository: vc.Lingua
tags: [lingua, ontologies]
updated: "2027-01-02"
---

# U.S. Legal Ontology

[Ont.Legal.US.v1](../ontology/legal/us/versions/v1.yaml) defines shared terminology for describing U.S. legal sources, forums, participants, proceedings, proof, and outcomes.

## Jurisdiction and authority

Record the governing legal system and the deciding forum separately. Federal and state courts have distinct court systems and grants of authority. Identifying a court or the location of a filing does not itself establish subject-matter jurisdiction, personal jurisdiction, or venue. Classify a cited source as binding or persuasive only in relation to a forum, issue, and applicable time. [Federal and state courts](https://www.uscourts.gov/about-federal-courts/court-role-and-structure/comparing-federal-state-courts)

## Worked example

A plaintiff files a civil complaint in a stated forum and seeks damages. Record the alleged conduct as an allegation and the requested damages as requested relief. If the court later makes a factual finding or enters judgment, record each with its source and scope. If a party files an appeal, link it to the decision for which review is sought. Preserve the original complaint, the later decision, and their distinct roles in the proceeding. [Federal civil cases](https://www.uscourts.gov/about-federal-courts/types-cases/civil-cases)

## Scope and sources

The [semantic rules](../ontology/legal/us/rules/v1.yaml) govern how to record facts, authority, and procedure. Jurisdiction-specific deadlines, jurisdictional thresholds, causes of action, and procedural requirements belong in separately scoped extensions or source references. The first package focuses on vocabulary shared across federal and state practice. It leaves detailed local, territorial, tribal, and practice-area vocabulary to future extensions. The ontology package includes [Human mappings](../ontology/legal/us/lexicons/human/v1.yaml) and [Wire mappings](../ontology/legal/us/lexicons/wire/v1.yaml). [Representation profiles](representation-profiles.md#industry-vocabularies)

- [U.S. Courts glossary](https://www.uscourts.gov/glossary)
- [Federal rules of practice and procedure](https://www.uscourts.gov/forms-rules/current-rules-practice-procedure)
- [United States Code](https://www.govinfo.gov/app/collection/USCODE)
- [Code of Federal Regulations](https://www.govinfo.gov/help/cfr)

---

[Documentation index](index.md) · [Table of contents](toc.md)
