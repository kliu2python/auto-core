# Strategic Improvement Plan: Bridging the Planning-Execution Gap

## 🎯 Objective
To improve the reliability of the automation system by reducing the abstraction gap between the **AI Planner** (high-level goals) and the **Executor/Supervisor** (low-level UI interactions).

---

## 🛠 Strategic Versions

### Version 1: The "Atomic Blueprint" (Enhanced Prompting)
**Concept**: Force the Planner to provide a "Technical Execution Blueprint" instead of a rough list of steps.
- **Planner Change**: Update `prompts/planner.md` to require:
    - **Pre-conditions**: Explicitly state what must be visible/loaded before the step starts.
    - **Step Anchors**: Mention specific, stable UI elements (IDs, labels) found in RAG snippets.
    - **Post-conditions**: Specific DOM changes or visual indicators that define "success".
- **Benefit**: Reduces ambiguity for the `Supervisor` and `Prosecutor`.

### Version 2: The "Meta-Lego" (Standardized Tooling)
**Concept**: Shift from "English descriptions" to "Lego-first" planning.
- **Workflow Change**: 
    - The Planner must strictly prioritize `CODE_ACTION` and `DB_BLOCK` blocks.
    - For `dynamic` steps, the Planner must include a "Knowledge Context" field containing the specific RAG snippet required to handle that UI.
- **Benefit**: Leverages pre-tested, deterministic logic (Legos) wherever possible.

### Version 3: The "Tactical Refiner" (Hierarchical Planning)
**Concept**: Add a just-in-time "Refiner" layer between Planning and Execution.
- **Architectural Change**: 
    - Introduce a `TacticalRefiner` agent.
    - When a `dynamic` step is reached, the Refiner analyzes the **Current Screenshot + Step Goal** and breaks it into 3-5 "Micro-Actions" (e.g., Click Menu -> Wait -> Click Sub-item).
- **Benefit**: Dynamic steps become small, manageable sub-plans that adapt to the *actual* live state of the UI.

---

## 📝 TODO List (Action Plan)

### Phase 1: Planning Optimization (Quick Wins)
- [ ] **Task 1.1**: Update `prompts/planner.md` to include "Pre-conditions" and "Success Criteria" in the JSON output schema.
- [ ] **Task 1.2**: Update `app/models/schemas.py` to support these new fields in the `TaskStep` model.
- [ ] **Task 1.3**: Enhance RAG retrieval to include "UI Metadata" (e.g., common selectors for specific products) alongside procedure text.

### Phase 2: Execution Intelligence (The "Harness")
- [ ] **Task 2.1**: Implement a "Look-Ahead" check in `supervisor.py`. Before starting a `dynamic` step, the agent must confirm the "Pre-conditions" are met.
- [ ] **Task 2.2**: Add an "Element Discovery" loop. If a target element isn't found, the Supervisor should try 1) Scrolling, 2) Refreshing, 3) Waiting, before failing.
- [ ] **Task 2.3**: Update the `Prosecutor` to use the new "Success Criteria" field for more accurate step validation.

### Phase 3: Advanced Architectures (The Refiner)
- [ ] **Task 3.1**: Create `app/engine/agent/refiner.py` to implement the "Tactical Refiner" agent.
- [ ] **Task 3.2**: Integrate the Refiner into `StreamingSupervisor._run_dynamic_step`.
- [ ] **Task 3.3**: Build a "Self-Correction" loop where if a Refiner's micro-plan fails, it generates a "Recovery Plan" based on the error message.

---

## 📈 Success Metrics
- **Step Pass Rate**: Increase in successfully completed individual steps.
- **Recovery Rate**: Percentage of UI errors resolved without manual intervention.
- **Plan Precision**: Correlation between the Planner's "Expected Result" and the Prosecutor's final validation.
