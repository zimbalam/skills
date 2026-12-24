# In Progress

Beta. These skills are public on purpose: try them and tell me what breaks. They're excluded from the plugin and the top-level README until they graduate to a stable bucket, they get no docs pages, and they can change or disappear without warning.

The plugin won't give you these. Install one directly:

```bash
npx skills@latest add mattpocock/skills --skill=<name>
```

- **[loop-me](./loop-me/SKILL.md)**: Grill yourself into implementable workflow specs over multiple sessions, using the current directory as a stateful workspace. User-invoked.
- **[writing-beats](./writing-beats/SKILL.md)**: Shape an article as a journey of beats, choose-your-own-adventure style. Pick a starting beat, write only that beat, then pivot to the next, until the article reaches a natural end.
- **[writing-fragments](./writing-fragments/SKILL.md)**: Grilling session that mines you for fragments (heterogeneous nuggets of writing) and appends them to a single document as raw material for a future article.
- **[writing-shape](./writing-shape/SKILL.md)**: Take a markdown file of raw material and shape it into an article paragraph by paragraph, arguing format choices at each step.
- **[claude-handoff](./claude-handoff/SKILL.md)**: Hand the current conversation off to a fresh background agent that picks up the work immediately, seeded with a handoff summary via `claude --bg`. User-invoked.
- **[setup-ts-deep-modules](./setup-ts-deep-modules/SKILL.md)**: Wire dependency-cruiser into a TypeScript repo so each package is a deep module: implementation hidden in subfolders, reachable only through its entry-point files, tests exercising it through those. User-invoked.
- **[software-factory](./software-factory/SKILL.md)**: Shared language for designing a software factory: the tasks it runs and the services it plugs into. Call it alongside a grilling session. User-invoked.
- **[chief-of-staff](./chief-of-staff/SKILL.md)**: Delegate the work to fresh subagents and remember what it taught you in a dated wiki, so the next session picks up the thread. User-invoked.
- **[perfect-docs](./perfect-docs/SKILL.md)**: The target state for a library's docs site: quick starts, Learn, Guides and Reference, one home per fact, concepts in learning-graph order, every code example checked against the source, every export covered, rigorous cross-links and redirects.
- **[xoi-kich-ban](./xoi-kich-ban/SKILL.md)**: Viết kịch bản một tập "Xôi Lèo Nhèo" (series video ngắn tiếng Việt về các hành tinh ký ức 8x 9x, người kể Xôi giọng Hà Nội): tra ký ức có nguồn, kiểm cái lệ, chọn lời giải, khung 12 nhịp, khoá đáp án, ba kiểu cài cắm, soát logic, sửa giọng, đoán mù ba phiên, soát chốt bản đem trình.
- **[xoi-giong](./xoi-giong/SKILL.md)**: Chọn giọng và thu lời dẫn một tập "Xôi Lèo Nhèo" bằng giọng máy: làm lại đúng thiết lập của người dùng trước, mỗi lượt đổi một thứ, tệp gốc tới tai người dùng trước mọi bộ lọc, tuyển nhiều vai mới một lượt, câu khó và tiếng đám đông, một danh sách phép ghép được phép, mỗi tệp một mã trong sổ tệp duyệt. Bản 4 (25/12/2026), đã qua một lượt soát logic, chưa chạy thử trên một tập thật.
