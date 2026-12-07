# Mathematics for AI / ریاضیات برای هوش مصنوعی

Canonical course order: [learning path](../../learning-paths/mathematics-for-ai.json). [Track metadata](track.json). This is a curriculum index, not a second copy of courses.

- **Existing:** elementary linear algebra (14 chapters), calculus (11), statistics and probability (18). Preserve existing slugs and audit real lessons before extending.
- **Pending:** discrete mathematics, PR #40; 67 authored lessons in the candidate branch. Do not copy its files or label it live. Add its slug to the learning path once the catalog entry is merged.
- **Previously planned:** mathematical optimization, spatial geometry and transformations.
- **New plans:** mathematical prerequisites, numerical methods, information theory, stochastic processes.
- **Matrix calculus:** extend calculus; reuse linear algebra Jacobian/backprop and shape material. Do not establish a competing calculus course.
- **Probability:** extend the existing statistics and probability course before considering a split.
- **AI lab execution:** [architecture and contract](../../../laboratories/README.md). Python is an optional practical layer, not a prerequisite to understanding proofs.

## Delivery order

1. Audit coverage against source roadmap and exact current lesson slugs; record missing, partial, covered and verified separately.
2. Fill verified gaps in existing courses using additive slugs and existing importer.
3. Author optimization, numerical methods, information theory, stochastic processes and prerequisites in draft workspaces; geometry remains a specialization.
4. Integrate discrete only through its existing PR and CMS gate.
5. Publish the path UI separately in the public frontend; JSON here does not automatically create a site path.

Reference syllabus: user-provided machine-learning.pdf p.1. New extensions are editorial choices, not items claimed to be in the PDF.
