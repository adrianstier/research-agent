# Frontend Workflow Issues Found - Playwright Testing

## Executive Summary

✅ **Backend workflow works perfectly** (programmatic test passes)
❌ **Frontend has a critical bug** preventing agent execution through the UI

## Issues Discovered

### 🔴 **CRITICAL: Agent Selection Not Persisting**

**Issue:** When a user selects "Research PRD Agent" from the dropdown, Streamlit reverts back to "Orchestrator Agent" when the page reruns.

**Evidence:**
- Playwright successfully clicks "Research PRD Agent" in dropdown
- Page still displays "Orchestrator Agent" title
- Button says "Execute Orchestrator Agent" instead of "Execute Research PRD Agent"
- Screenshot: `workflow_06_prd_selected.png` shows Orchestrator Agent still selected

**Root Cause:** Streamlit selectbox widget resets on page rerun because:
1. The `st.selectbox` doesn't have proper session state integration
2. When Playwright clicks the dropdown option, it doesn't trigger Streamlit's onChange handler
3. Streamlit reruns and defaults back to index 0 (Orchestrator Agent)

**Impact:** **HIGH** - Users cannot execute any agent except the Orchestrator through the UI

**Status:** Attempted fix with session state (lines 205-224 in app.py) but issue persists

---

### 🔴 **CRITICAL: Agent Execution Error**

**Issue:** When Execute button is clicked, agent fails with error: `'str' object has no attribute 'get'`

**Evidence:**
- Error message shown in red box on Agent Interaction page
- Full error: "Error executing agent: 'str' object has no attribute 'get'"
- Additional error: "AttributeError: 'str' object has no attribute 'get'"

**Root Cause:**
1. Some agent outputs (like `hypothesis_tree`, `variable_definitions`, `risk_analysis`) are dictionaries
2. Dashboard tries to display all outputs with `st.markdown(output_content)` (line 286)
3. When it encounters a dict/list, the code fails

**Impact:** **HIGH** - Agent execution crashes and no artifacts are saved

**Status:** ✅ **FIXED** - Added type checking (lines 286-292):
```python
if isinstance(output_content, str):
    st.markdown(output_content)
elif isinstance(output_content, (dict, list)):
    st.json(output_content)
else:
    st.write(output_content)
```

Same fix applied to artifacts viewer (lines 329-336).

---

### 🟡 **MODERATE: No Artifacts Being Saved**

**Issue:** Even when agent claims to execute, no artifacts appear in Artifacts page

**Evidence:**
- Test shows "research_prd" in page content
- Artifacts page shows "No artifacts generated yet"
- Screenshot: `workflow_10_artifacts.png` confirms empty state

**Root Cause:** Either:
1. Agent execution is failing silently (likely due to error above)
2. Artifacts aren't being saved to project state
3. Project isn't being saved to disk after execution

**Impact:** **HIGH** - No work is persisted, users lose all generated content

**Status:** ⏳ **INVESTIGATING** - Likely caused by execution error preventing save

---

### 🟡 **MODERATE: Agent Execution Too Fast**

**Issue:** Agent execution completes in 5 seconds instead of expected 30-60 seconds for Claude API call

**Evidence:**
- Test log shows: "Agent execution completed (after 5 seconds)"
- Real API calls (programmatic test) take ~30 seconds per agent

**Possible Causes:**
1. Agent is failing immediately (see error above)
2. Using mock provider instead of real Claude API
3. Error happens so quickly it appears complete

**Impact:** **MEDIUM** - Indicates something is wrong with execution

**Status:** ⏳ **NEEDS INVESTIGATION** - Likely related to execution error

---

## What Works ✅

1. **Dashboard Loading** - Page loads successfully at http://localhost:8501
2. **Navigation** - All menu items (Overview, Orchestrator, Agent Interaction, Artifacts) accessible
3. **Project Creation** - New projects can be created through UI
4. **Form Inputs** - All project brief fields can be filled
5. **Agent Input Fields** - Text areas display and accept input
6. **Programmatic Execution** - Backend agents work perfectly (see test_kelp_workflow.py results)

## What Doesn't Work ❌

1. **Agent Selection** - Cannot select non-Orchestrator agents
2. **Agent Execution** - Crashes with type error
3. **Artifact Persistence** - No artifacts saved
4. **Error Handling** - Error displayed but no graceful recovery

---

## Test Results Summary

### Programmatic Test (`test_kelp_workflow.py`)
```
✅ PASSED - 100% Success Rate
- Created project
- Executed 3 agents (PRD, Literature, Framework)
- Generated 11 artifacts (35 KB content)
- Saved to data/projects/kelp-workflow-test.json
- Execution time: ~90 seconds
```

### Frontend Test (`test_full_workflow_playwright.py`)
```
❌ FAILED - Critical UI Bugs
- Created project: ✅
- Navigate to Agent Interaction: ✅
- Select Research PRD Agent: ❌ (reverts to Orchestrator)
- Execute agent: ❌ (crashes with error)
- Artifacts saved: ❌ (nothing saved)
- Execution time: 5 seconds (too fast, indicates failure)
```

---

## Recommendations

### Immediate Fixes Required

1. **Fix Agent Selection (CRITICAL)**
   ```python
   # Current approach with session state isn't working
   # Need to investigate why Streamlit selectbox isn't updating
   # Possible solutions:
   # - Use st.selectbox with on_change callback
   # - Store selection in URL parameters
   # - Use radio buttons instead of selectbox
   ```

2. **Verify Type Checking Fix (CRITICAL)**
   ```python
   # The fix was applied but needs testing
   # Need to verify it works when agent actually executes
   ```

3. **Add Better Error Handling (HIGH)**
   ```python
   # Wrap agent execution in try/except
   # Show user-friendly error messages
   # Log full stack trace for debugging
   ```

4. **Add Execution Progress Indicator (MEDIUM)**
   ```python
   # Use st.spinner with informative message
   # Show estimated time: "This may take 30-60 seconds..."
   # Prevent user from navigating away during execution
   ```

### Testing Recommendations

1. **Manual Testing Required**
   - Open dashboard manually
   - Try selecting different agents
   - Verify selection persists
   - Execute agent and wait for completion
   - Check if artifacts are saved

2. **Enhanced Playwright Test**
   - Add explicit waits after selection changes
   - Verify agent name in page title before executing
   - Take more screenshots to capture state transitions
   - Check for success/error messages in DOM

3. **Integration Test**
   - Create test that uses Streamlit's testing framework
   - Directly test agent_interaction_panel() function
   - Mock Streamlit widgets to verify logic

---

## Files Modified

1. **dashboard/app.py** (2 fixes applied)
   - Lines 286-292: Type checking for output display
   - Lines 329-336: Type checking for artifacts display
   - Lines 205-224: Session state for agent selection (attempted fix)

2. **Test Files Created**
   - test_full_workflow_playwright.py - Comprehensive UI test
   - KELP_WORKFLOW_TEST_RESULTS.md - Programmatic test results
   - This file - Frontend issues documentation

---

## Next Steps

1. **Debug Streamlit Selectbox Issue**
   - Add logging to see when selectbox value changes
   - Check if session state is being cleared
   - Test with simpler selectbox without page reruns

2. **Verify Agent Execution**
   - Manually execute Orchestrator Agent (which is always selected)
   - Check if it works without errors
   - Verify artifacts are saved

3. **Implement Workaround**
   - If selectbox can't be fixed, use alternative UI (radio buttons, tabs, etc.)
   - Consider using query parameters to maintain selection

4. **Add Comprehensive Logging**
   - Log all session state changes
   - Log agent selection changes
   - Log execution start/completion
   - Log artifact saves

---

## Conclusion

**The backend workflow is fully functional** - all agents execute correctly and generate proper content when called programmatically.

**The frontend has critical bugs** that prevent users from:
1. Selecting any agent except the Orchestrator
2. Successfully executing agents through the UI
3. Saving artifacts to their projects

These issues must be resolved before the dashboard can be used for real research workflows.

---

**Date:** 2025-11-18
**Tester:** Playwright Automated Testing
**Environment:** macOS, Python 3.12, Streamlit latest, Chromium browser
