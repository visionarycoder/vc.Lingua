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
