# Tasks and workflows

A Task is the durable unit of accountable work. An Attempt is one execution of a Task. A Workflow contains Tasks. The Tasks work toward one Goal.

Assignment and ownership are different facts. Assignment does not transfer ownership.

A Task dependency graph must not contain a cycle.

Example (Wire message):

    Lingua.v1 @validator<<manager#m9:Decl wta#validate-auth := va sp#auth [fr=".NET",cla="C#"]

Example (Wire message):

    Lingua.v1 @validator<<manager#m10:Req wo#auth/wta#validate-auth

Example (Wire message):

    Lingua.v1 @manager<<validator#m11:Decl wo#auth/wta#validate-auth/at#1 -> ac

## Workflow states

A Task moves through the states in the taskLifecycle table
(ontology/software/workflow/v1.yaml). An Attempt does not have review
states. Review is a Task fact.

| State | Meaning | Next states |
|-------|---------|-------------|
| Pending | The Task waits for its dependencies. | Ready, Canceled |
| Ready | The dependencies are complete. The Task can start. | Active, Canceled |
| Active | Work is in progress. | Complete, Blocked, Error, Canceled, InReview |
| Blocked | A condition outside the Task stops the work. | Ready, Canceled |
| InReview | The work is complete and waits for review. | Approved, Rejected, Canceled |
| Approved | A reviewer accepted the work. | Complete, Canceled |
| Rejected | A reviewer requested changes. | Active, Canceled |
| Complete | The Task is finished. | (terminal) |
| Error | The Task failed. | (terminal) |
| Canceled | The Task was canceled. | (terminal) |

Review states record review facts. Lingua does not grant authorization.

Example (Wire message):

    Lingua.v1 @dev<<reviewer#m12:Decl wo#auth/wta#validate-auth -> rev

Example (Wire message):

    Lingua.v1 @reviewer<<dev#m13:Decl wo#auth/wta#validate-auth -> sap

Example (Wire message):

    Lingua.v1 @reviewer<<dev#m14:Decl wo#auth/wta#validate-auth -> rej
