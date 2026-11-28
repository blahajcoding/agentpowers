# QA

Pick the mode:

**Computer-use mode** (model can drive a browser or desktop):
Run the app. Walk the main flow, then try to break it: empty inputs, wrong types, rapid clicks, back button, refresh mid-action. Report each failure with exact steps.

**Test mode** (no computer use):
Write edge-case tests for the changed code: empty, null, huge, malformed, concurrent. Run them. Report failures with the failing input.

Output: pass/fail list. For each failure: steps or input, expected, actual. No fixes, report only. Max 300 words.
