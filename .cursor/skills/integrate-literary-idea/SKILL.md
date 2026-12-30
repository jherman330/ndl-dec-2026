---
name: integrate-literary-idea
description: Develop a literary idea with the author, assess whether it is ready for NDL planning, propose integration or carry out authorized changes. Use for story ideas from conversation, pasted proposals, captured notes or editorial findings, including changes to existing arcs and scenes.
---

# Integrate a literary idea

Start where the author is. In discussion, give a short editorial judgment, the concern or opportunity that matters most and a focused creative question only if it helps. Keep file management and process in the background. In read-only mode, leave even the register and checkpoint untouched.

## Find the right scope

Identify the intended reader experience and what the author wants to preserve. Separate commitments from examples, suggestions and open possibilities. Check the relevant source and current artifacts on disk. Follow dependencies as far as the risk warrants.

For a small joke, check the surrounding moment and voice. For a recurring object, trace setup, knowledge, continuity and payoff. For a new scene, test pacing and journey contribution. For changes spanning scenes, capabilities or prior decisions, consult [impact review](references/impact-review.md). Use it also for a requested formal proposal.

Challenge weak causality, redundant material, premature disclosure or a missed opportunity. Say when an existing moment can carry the idea. Distinguish a material problem from a preference. Recommend dropping an idea if it weakens the story.

## Decide what is ready

Ask whether an open choice could change the proposed artifact. A credible motive and destination can be enough for the spine while the route and individual actions remain open. Preserve such latitude explicitly. If the author asks about readiness, say which layer is ready and what still needs development.

Read approval in context. Agreement on an idea, permission to integrate it and permission to execute prose or approval actions have distinct scopes. A single instruction can grant several. Honor prior authorization. When asked to review and implement unless there is a material issue, do both without another confirmation.

Pause affected work for a consequential unresolved choice, unauthorized canon change, ambiguous supersession or significant consequence beyond scope. Explain the existing constraint, consequence and recommended tradeoff. Ask only for the decision needed. Continue independent authorized work. When approval is partial, respect dependencies and leave the remainder open.

## Integrate within authorization

Apply routine consistency edits autonomously within scope. Use the project's existing artifact contracts in [AGENTS.md](../../../AGENTS.md). For a full scene pass follow [author-book](../author-book/SKILL.md). Avoid triggering a complete scene pass for a planning edit. Preserve original ideas, historical decisions and approvals. Record material decisions and what they supersede.

Keep planning free to improve on the current page. Flag affected scenes and valuable material to carry forward. Preserve prose, observations and approval history during planning. For separately authorized revisions use [revise-prose](../revise-prose/SKILL.md). Preserve distinctive dialogue, imagery, humor and emotional beats where possible. Recommend [compare-prose](../compare-prose/SKILL.md) after substantial revisions.

When authorized to persist an idea or its progress, update the project's index, such as the [Anvernish register](../../../docs/reconciliation/literary-ideas.md). Link the original source, decisions and actual destinations. Distinguish planned work from evidence on the page. Keep discussion in chat unless persistence is authorized.

## Finish

Check the diff against scope and existing local work. Verify affected references, continuity and selection freshness where relevant. Run `python -m ndl validate` for NDL changes and applicable focused checks. Compare with the known backlog, fix new errors and preserve unrelated discrepancies. Update the recovery checkpoint where applicable. For authorized publication, commit only intended files, push the working branch and compare local HEAD with the remote branch hash. Respect branch restrictions.

Report the result briefly, including material decisions, affected artifacts, remaining work, validation and verified commit when applicable.
