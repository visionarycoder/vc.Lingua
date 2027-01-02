---
title: "Artifact addressing"
description: "Identify an artifact and resolve an ambiguous reference."
document-type: reference
repository: vc.Lingua
tags: [lingua, workflows]
updated: "2027-01-02"
---

# Artifact addressing

An ArtifactId, ArtifactAddress, ArtifactSpace, ArtifactContext, and ArtifactRevision are different concepts.

- An ArtifactId identifies one Artifact. It does not change when the Artifact moves.
- An ArtifactAddress specifies the logical location of an Artifact.
- An ArtifactSpace defines the root resolution domain.
- An ArtifactContext defines the base context for a local reference.
- An ArtifactRevision identifies a recorded version or snapshot.

A local reference (Human LOCAL-REFERENCE):

    Service#orders

A qualified ArtifactAddress (Human PATH-REFERENCE):

    Solution#commerce/Application#ordering/Service#orders

A code address (Human PATH-REFERENCE):

    Repository#commerce/Project#ordering/Namespace#ordering-domain/Class#order-manager/Method#create

A slash specifies semantic containment. A slash does not specify a file-system path.

A local reference must have one match in the active ArtifactContext. The reference parser checks the shape and subject tokens. A consuming runtime looks up the actual artifact and validates the containment path. The [Software containment table](../ontology/software/containment/v1.yaml) defines allowed parent and child types and requires at most one canonical container per artifact.

For industry references, the selected profile resolves the subject token to an ontology version and local concept ID. The instance identifier after `#` is resolved separately in the active artifact context.

Example (Human LOCAL-REFERENCE):

    CivilComplaint#complaint-one

The error registry defines `E400` for a missing reference and `E401` for an ambiguous reference. Use a qualified address when a local reference has more than one match. [Err.v1](../errors/versions/v1.yaml)

---

[Documentation index](index.md) · [Table of contents](toc.md)
