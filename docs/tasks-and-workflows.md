---
title: "Tasks and workflows"
description: "Check Task and Attempt states, transitions and dependencies."
document-type: reference
repository: vc.Lingua
tags: [lingua, workflows]
updated: "2027-01-02"
---

# Tasks and workflows

A Task is the durable unit of accountable work. An Attempt is one execution of a Task. A Workflow contains Tasks. The Tasks work toward one Goal.

Assignment and ownership are different facts. Assignment does not transfer ownership.

A Task dependency graph must be acyclic. A Task can have at most one active Attempt. A retry creates a new Attempt.

The task-reference grammar accepts subjects from the Software work domain. An operation inside a task can reference a registered industry subject through the active profile. [Grammar](../grammar/versions/v1.ebnf)

Example (Wire message):

    Lingua.v1 @validator<<manager#m9:Decl wta#validate-auth := va sp#auth [fr=".NET",cla="C#"]

Example (Wire message):

    Lingua.v1 @validator<<manager#m10:Req wo#auth/wta#validate-auth

Example (Wire message):

    Lingua.v1 @manager<<validator#m11:Decl wo#auth/wta#validate-auth/at#1 -> ac

## Workflow states

The [workflow tables](../ontology/software/workflow/v1.yaml) define the allowed transitions for Tasks and Attempts. Review states apply to the Task.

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

An Attempt begins in Pending and can move to Active or Canceled. Active can move to Complete, Blocked, Error, or Canceled. Blocked can return to Active or move to Canceled. Complete, Error, and Canceled are terminal for an Attempt.

A consuming runtime enforces these transitions. Review messages record review facts. External governance determines who can review or approve a Task.

Example (Wire message):

    Lingua.v1 @reviewer<<dev#m12:Decl wo#auth/wta#validate-auth -> rev

Example (Wire message):

    Lingua.v1 @dev<<reviewer#m13:Decl wo#auth/wta#validate-auth -> sap

Alternative review disposition (Wire message):

    Lingua.v1 @dev<<reviewer#m14:Decl wo#auth/wta#validate-auth -> rej

---

[Documentation index](index.md) · [Table of contents](toc.md)
