---
name: content-delivery
description: Use to deliver a file, lesson card or report in chat.
license: MIT
metadata:
  tags: '["доставка", "файлы", "карточки", "отчёты", "владелец"]'
  related_skills: '["lesson-card", "research-digest"]'
  version: 1.0.0
  author: Hermes Agent
  portable-edition: project-orchestrator-0.4.8
---

# Deliver content to the recipient

Use for a file, report, plan, lesson card, export, or changes, and when choosing between a message and an attachment.

## Procedure

1. Put the substantive readable answer in the message using supported formatting or plain text. A required conclusion must be visible even when the recipient's client cannot show a complex table or HTML.
2. Establish what the current surface supports: attachment, download card, allowed link, or file transfer tool. Verify that a link works for the recipient before treating a local path as access. If no channel is available, state the limitation and provide useful content inline. Record the file as undelivered.
3. Deliver from a stable, authorized project directory. Verify the exact name, existence, and access on the host serving the session. A file on the UI machine in a remote session may be absent from the backend. Quoting or escaping spaces cannot make it accessible on another host.
4. Check the assembled message against the actual client's format: exact address, markup, directive placement, and download method. Treat examples as syntax. Use only supported URL schemes and avoid promising that a bare path opens.
5. Choose the supported mode for the artifact. Deliver HTML as a file by default. Embed it only when requested and supported. Office files normally need downloading and opening in the appropriate application. A binary text preview cannot verify them. Use inline PDF and image previews only when available.
6. For critical deliveries, request specific confirmation: «скачал, сохранил, открыл в приложении» or «открыл предпросмотр». The sender confirms existence and the recipient confirms access and opening. Content acceptance remains separate. Report the artifact as prepared or sent until opening is confirmed.
7. On error, identify the exact action and button and inspect the source message fragment, address, host, and access. Check whether a text preview was chosen instead of download before attributing a binary display to the file. Diagnose extension, spaces, and UI close-button behavior based on evidence. Do not generalize a local failure to every client.
8. When the recipient points to a successful prior delivery, use authorized targeted history search and repeat the observed method. The extension alone does not show the actual channel. Do not read the entire conversation for one formatting detail.

## Example for a compatible client

Use a raw line such as `MEDIA:/абсолютный/путь` only if current documentation or observed behavior confirms that this client supports it. It occupies the entire nonempty line, with blank lines around it and no Markdown link, code, quotes, table, or caption. The path must exist on the session source and be accessible to its delivery mechanism. This example describes syntax and does not create an attachment or imply support elsewhere.

Use other inline preview directives only on explicit request with confirmed support for the current surface. Replace a failed channel only with a verified one. Check local link validity, downloading, and recipient opening separately.

## Lesson cards

Put the full card in the message with fact and source, cause or hypothesis, rule with scope and force, verification, status, and location. Use HTML only on request. See `lesson-card` for presentation and `lesson-marker` for lifecycle.

## Portable edition and shared agreement

This portable edition removes personal profile data and retains original attribution and licensing. The common agreement is in [project-orchestrator/SKILL.md](../project-orchestrator/SKILL.md) and [references/workflow.md](../project-orchestrator/references/workflow.md). Relative links describe the package layout. After installation, locate `project-orchestrator` through the project entry or installed skill map. If it is absent, use the saved `package_root/skills/project-orchestrator/`. Read the root `legal/`, DEPENDENCIES and MANIFEST from the recorded `package_root`, without assuming a fixed `../../../` path. Private operator/intake/common-rules are unnecessary. Read the applicable agreement before dependent project work. If a required input is unavailable, name the gap without inventing its contents.

Saved user exceptions can change format, document organization, and review recommendations within scope. Safety, authorization, stop instructions, truthful reporting, and current state still apply. Preparing text, installation, and publication are distinct. For requested deployment, obtain missing components through supported mechanisms after checking provenance and safety. Preserve existing copies unless replacement is authorized. Reading commands does not authorize running them.

An immediate stop halts new actions, including a final state write. Plan, read, write, transfer, install, and external actions require their applicable permissions. Respect technical denials. If tools are unavailable, provide usable text for manual application and state whether it was saved or executed. Track file existence, logical checks, execution, independent conclusions, recipient opening, and human acceptance as separate observations.
