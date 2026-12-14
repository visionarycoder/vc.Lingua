# Tasks and workflows

A Task is the durable unit of accountable work. An Attempt is one execution of a Task. A Workflow contains Tasks. The Tasks work toward one Goal.

Assignment and ownership are different facts. Assignment does not transfer ownership.

A Task dependency graph must not contain a cycle.

Example task definition:

    Decl Task#validate-auth := Val Spec#auth [Frmw=.NET,Lang=C#]

Example managed request:

    Lingua.v1 @validator<<manager#m10:Req Wkfl#auth/Task#validate-auth

Example Attempt state:

    Lingua.v1 @manager<<validator#m11:Decl Wkfl#auth/Task#validate-auth/Atmp#1 -> Act
