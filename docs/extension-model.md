# Extension model

Ont.Software.v1 defines general enterprise software-development concepts. Product-specific and methodology-specific concepts belong in extension ontologies.

Illustration:

    Ont.CSharp.v1
    Ont.DotNet.v1
    Ont.Azure.v1
    Ont.Sql.v1
    Ont.Git.v1
    Ont.Vbd.v1

An extension must not change the meaning of a published core concept.

## Industry ontologies

The language manifest registers industry ontology version manifests under <code>domainOntologies</code>. Register each dependency before its dependents. Each registered manifest declares its ontology ID and status, its scope, its direct dependencies by exact version ID, and a path to the concept directory relative to the manifest. A manifest can also declare a relative path to its rules.

A rule declares an ID, a requirement, and its concept references. A concept reference has the form <code>&lt;ontology-version-id&gt;:&lt;local-concept-id&gt;</code> and can refer to concepts in the rule's own ontology or a declared direct dependency. These identifiers are used in the specification. Grammar and lexical profiles define how terms are expressed in messages.

[Trading and Day Trading](trading-and-day-trading.md) are the first registered industry ontologies. The Day Trading manifest depends on Trading. The [U.S. Legal ontology](us-legal-ontology.md) registers independently.

Register an ontology's Human and Wire mappings together under `domainLexicons` in the language manifest. Keep each mapping file in its ontology package under <code>lexicons/human/</code> or <code>lexicons/wire/</code>. The file declares its base profile and ontology version, then maps each local concept ID to one token. The validator checks token uniqueness across all mappings loaded into a profile. See [Representation profiles](representation-profiles.md#industry-vocabularies).
