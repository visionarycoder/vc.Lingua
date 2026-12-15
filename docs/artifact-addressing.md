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

    Repository#commerce/Project#ordering/Class#order-manager/Method#create

A slash specifies semantic containment. A slash does not specify a file-system path.

A local reference must have one match in the active ArtifactContext. The resolver must not guess when a local reference is ambiguous.
