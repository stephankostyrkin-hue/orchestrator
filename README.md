# Orchestrator · v1

[Русский](README.ru.md)

![Orchestrator](assets/orchestrator-01-workshop.png)

New AI tools, methods and advice appear all the time. Meanwhile, you have a project to build, and you want to know you've considered what matters. That's why I put together Orchestrator.

It combines my experience as a product manager with selected ready-made skills and practices from public projects. Orchestrator gives the agent a way to work throughout the project: clarify the request, choose and apply methods, recognise decisions that need your input, check results, and preserve what is needed to continue.

You can investigate an idea, design a product, build it, release it and keep improving it. The agent chooses the stages your project needs. Research informs a decision, that decision shapes implementation, and verification returns to what you wanted to achieve.

You set the intent and acceptance criteria. The agent clarifies the context, proposes an approach, performs the work it can, and comes back to you for consequential decisions.

Each project has its own memory: decisions, their reasons, results and accepted corrections live in a clear file structure. When you return, the agent can recover what has already been decided and where to pick up.

Useful ways of working with AI can also become shared rules that you bring to other projects. You build both a history of the work and your own approach to working with AI.

Connect the kit using the included instructions, and start with a real task from your project.

## How Orchestrator works

The agent starts from the outcome you want and the state of the project. It selects relevant stages and methods, does the work available to it and checks the result against the criteria. A small task can take one stage. In a larger project, the result of one stage informs the next.

You make consequential decisions. The agent records the reasons, verification results and next step in authorised project files. A confirmed practice can become a shared rule for other projects.

Core includes the coordinating skill, pipeline and templates. Full adds 42 specialist methods. Developer Tools is a separate set of programs for file checks, available on request in a compatible environment.

## Pipeline stages

| Stage | How it works | What it helps you do |
|---|---|---|
| 00 · Discussion | Clarifies intent and picks a starting point. | Decide whether an idea is worth pursuing. |
| 01 · Problem framing | Records the user, problem, scope and success criteria. | Define what to do and why. |
| 02 · Problem discovery | Collects evidence, synthesises interviews and flags gaps. | Find where the problem occurs and what to test. |
| 03 · Strategy and positioning | Compares directions and states the bet, value and exclusions. | Decide whom the product serves and how. |
| 04 · Business planning and economics | Connects hypotheses to costs, risks and metrics. | Decide whether to invest and how much to take on. |
| 05 · Design, UX and hypothesis testing | Maps flows and states and helps build and test a prototype. | See whether someone can complete the task. |
| 06 · Requirements and planning | Links requirements, work order, dependencies and acceptance criteria. | Agree what belongs in the work and what counts as done. |
| 07 · Architecture | Plans system boundaries, data, integrations and rollback. | Choose an implementation you can evolve and maintain. |
| 08 · Build | Builds code or materials and links changes to requirements and checks. | Get a result you can verify. |
| 09 · Independent testing and acceptance | Checks against acceptance criteria and records evidence and gaps. An independent pass depends on the available environment. | Decide what to accept and what to fix. |
| 10 · Release and handoff | Prepares a version, change notes and handoff, with staging and recovery checks for software. | Deliver the result and know how to handle a problem. |
| 11 · Analytics and iteration | Defines events and metrics, reviews available data and proposes the next step. | Understand the release impact and choose what to change next. |

## Agent prompt

```text
Get the repository files from https://github.com/stephankostyrkin-hue/orchestrator and connect the skill only to the current project. Check the file set and hashes against package/MANIFEST.json, copy complete folders, and preserve existing rules and versions. Ask for the project path if you cannot identify it. If setup is blocked, explain the limitation and help in chat using any files you can read.Report separately what was downloaded, what was installed and what is only being used from source. If the skill directory is read-only, use the source for this task and state that activation in future chats is unverified. Keep program execution and global settings outside setup.

Connect Core unless I named a different profile. Follow package/skills/project-orchestrator/references/deployment.md for an unpacked source, including path, folder and project entry checks. Verify the setup and read first-task.md. If the task is clear, start and produce one useful result. If I provided only material, suggest one task based on it. If there is no task or material, ask “What outcome do you want from this project?” Record progress in the project files I have authorised.
```

## Terms and sources

[Distribution terms](package/DISTRIBUTION-TERMS.md) · [Third-party notices](package/THIRD-PARTY-NOTICES.md) · [Verification record](package/docs/VERIFICATION.md)
