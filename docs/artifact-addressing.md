# Artifact addressing

An ArtifactId, ArtifactAddress, ArtifactSpace, ArtifactContext, and ArtifactRevision are different concepts.

- An ArtifactId identifies one Artifact. It does not change when the Artifact moves.
- An ArtifactAddress specifies the logical location of an Artifact.
- An ArtifactSpace defines the root resolution domain.
- An ArtifactContext defines the base context for a local reference.
- An ArtifactRevision identifies a recorded version or snapshot.

A local reference:

    Svc#orders

A qualified ArtifactAddress:

    Soln#commerce/App#ordering/Svc#orders

A code address:

    Repo#commerce/Proj#ordering/Clas#order-manager/Meth#create

A slash specifies semantic containment. A slash does not specify a file-system path.

A local reference must have one match in the active ArtifactContext. The resolver must not guess when a local reference is ambiguous.
