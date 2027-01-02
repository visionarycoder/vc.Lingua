---
title: "Extension model"
description: "Decide where to add concepts and register dependencies."
document-type: reference
repository: vc.Lingua
tags: [lingua, maintenance]
updated: "2027-01-02"
---

# Extension model

Ont.Software.v1 defines general enterprise software-development concepts. Product-specific and methodology-specific concepts belong in extension ontologies.

Illustration:

    Ont.CSharp.v1
    Ont.DotNet.v1
    Ont.Azure.v1
    Ont.Sql.v1
    Ont.Git.v1
    Ont.Vbd.v1

Preserve the meaning of every published identifier and token when extending a component.

## Industry ontologies

The language manifest registers industry ontology version manifests under <code>domainOntologies</code>. Register each dependency before its dependents. Each registered manifest declares its ontology ID and status, its scope, its direct dependencies by exact version ID, and a path to the concept directory relative to the manifest. A manifest can also declare a relative path to its rules.

A rule declares an ID, a requirement, and its concept references. A concept reference has the form <code>&lt;ontology-version-id&gt;:&lt;local-concept-id&gt;</code> and can refer to concepts in the rule's own ontology or a declared direct dependency. These identifiers are used in the specification. Grammar and lexical profiles define how terms are expressed in messages.

See the [Trading and Day Trading guide](trading-and-day-trading.md) for a registered dependency. The Day Trading manifest depends on Trading. The [U.S. Legal ontology](us-legal-ontology.md) registers independently.

Register an ontology's Human and Wire mappings together under `domainLexicons` in the language manifest. Keep each mapping file in its ontology package under <code>lexicons/human/</code> or <code>lexicons/wire/</code>. The file declares its base profile and ontology version, then maps each local concept ID to one token. Each profile must map every concept exactly once, and its tokens must be unique across Software and all registered industry mappings for that profile. The reference parser keeps the ontology version in the resolved identifier for an industry concept. See [Representation profiles](representation-profiles.md#industry-vocabularies).

---

[Documentation index](index.md) · [Table of contents](toc.md)
